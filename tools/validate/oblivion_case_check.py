"""Structure check for .tes4test case files.

    python tools/validate/oblivion_case_check.py <case folder> [more folders]

Rules enforced, from docs/audits/oblivion_quest_runs.md:
  * `case <snake_name>` ... `end`, nothing but comments outside a case;
  * step keywords are `TestStepNames()` in tes_runtime/common/test_runner.cpp
    (run/wait/expect/talk/ask/choose/bye/button/activate/until/pick/close/take/
    console/persuade/sleep/walk/follow/defend/punch/rest/steer/approach/pace/
    hear/unsaid/said/unlisted) plus `probe <ref>` (a harness annotation); any
    other line must sit inside a `run` block (console lines only);
  * `until <int> <condition>`, `expect <condition>`, `ask "<topic>"`,
    `hear <ticks> <speaker|any> <text>`, `probe <ref>`;
  * no `pace` (no case slows the game) and no bare `tgm` (`--fast`
    already runs it);
  * every line has balanced double quotes.
"""
import os
import re
import sys

STEPS = {'run', 'wait', 'expect', 'talk', 'ask', 'choose', 'bye', 'button',
         'activate', 'until', 'pick', 'close', 'take', 'console', 'persuade',
         'sleep', 'walk', 'follow', 'defend', 'punch', 'rest', 'steer',
         'approach', 'pace', 'hear', 'unsaid', 'said', 'unlisted'}
CASE = re.compile(r'^case\s+([a-z0-9_]+)$')
UNTIL = re.compile(r'^until\s+\d+\s+\S')
FORBIDDEN = re.compile(r'^\s*(pace|tgm)\b', re.I)


def complain(bad, path, lineno, text):
    """Records one violation of `path`."""
    bad.append('%s:%d %s' % (os.path.basename(path), lineno, text))


def step_problem(first, rest, line):
    """The argument violation in a step line, or ''."""
    if first == 'until':
        return '' if UNTIL.match(line.strip()) else 'until needs a tick count: %r' % line.strip()
    if first == 'expect':
        return '' if rest else 'expect needs a condition'
    if first == 'ask':
        return '' if rest.startswith('"') and rest.endswith('"') else 'ask needs a quoted topic: %r' % line.strip()
    if first == 'hear':
        return '' if len(rest.split(None, 2)) >= 3 else 'hear <ticks> <speaker|any> <text>: %r' % line.strip()
    if first in ('talk', 'activate', 'take', 'approach') and not rest:
        return '%s needs a target' % first
    return ''


def check_probe(bad, path, no, rest, in_run):
    """Validates a `probe` line against its run block."""
    if not in_run:
        complain(bad, path, no, 'probe outside a run block')
    if not rest:
        complain(bad, path, no, 'probe needs a reference')


def check_boundary(bad, path, no, first, rest, line, state):
    """Opens or closes a case on `case`/`end`; whether the line was a boundary."""
    if first == 'case':
        if state['case']:
            complain(bad, path, no, 'case inside case %r' % state['case'])
        if not CASE.match(line):
            complain(bad, path, no, 'bad case header: %r' % line)
        state['case'], state['in_run'] = line.split(None, 1)[1].strip(), False
        return True
    if first == 'end' and not rest:
        if not state['case']:
            complain(bad, path, no, 'end outside a case')
        state['case'], state['in_run'] = None, False
        return True
    return False


def check_line(bad, path, no, line, state):
    """Validates one code line; updates `state` {'case', 'in_run'}."""
    if line.count('"') % 2:
        complain(bad, path, no, 'unbalanced quotes: %r' % line.strip())
    first = line.split()[0].lower()
    rest = line.split(None, 1)[1].strip() if len(line.split()) > 1 else ''
    if FORBIDDEN.match(line):
        complain(bad, path, no, 'forbidden step: %r' % line.strip())
        return
    if check_boundary(bad, path, no, first, rest, line, state):
        return
    if not state['case']:
        complain(bad, path, no, 'line outside a case: %r' % line.strip())
        return
    if first == 'run':
        if rest:
            complain(bad, path, no, 'run takes no arguments')
        state['in_run'] = True
        return
    if first == 'probe':
        check_probe(bad, path, no, rest, state['in_run'])
        return
    if first in STEPS:
        state['in_run'] = False
        problem = step_problem(first, rest, line)
        if problem:
            complain(bad, path, no, problem)
        return
    if not state['in_run']:
        complain(bad, path, no, 'console line outside a run block: %r' % line.strip())


def check(path):
    """Every violation in one file, as strings."""
    bad = []
    state = {'case': None, 'in_run': False}
    with open(path, encoding='utf-8', errors='replace') as handle:
        lines = handle.readlines()
    for no, raw in enumerate(lines, 1):
        line = raw.rstrip('\n').split('#', 1)[0].rstrip()
        if line.strip():
            check_line(bad, path, no, line, state)
    if state['case']:
        complain(bad, path, len(lines), 'case %r never ends' % state['case'])
    return bad


def main(argv):
    """Checks every .tes4test file in the given folders; 1 when anything is flagged."""
    if len(argv) < 2:
        print(__doc__)
        return 2
    total, files = [], 0
    for folder in argv[1:]:
        for name in sorted(os.listdir(folder)):
            if name.endswith('.tes4test'):
                files += 1
                total += check(os.path.join(folder, name))
    for bad in total:
        print('FLAG', bad)
    print('%d case file(s), %d flag(s)' % (files, len(total)))
    return 1 if total else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
