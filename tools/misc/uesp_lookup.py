#!/usr/bin/env python3
"""Search / extract pages from the UESP wiki XML dump, plain or .bz2.

The dump is found automatically: the newest `uespwiki-*-current.xml*` across
docs/reference (the in-repo copy) and references/UESP. It is ~1.1 GB and 463k
pages, so this streams it with iterparse and never holds more than one page in
memory.

Usage:
    # list page titles matching a regex (case-insensitive)
    python tools/misc/uesp_lookup.py --find "Dialogue.*Hello|Greeting"

    # print one page's wikitext
    python tools/misc/uesp_lookup.py --page "Tes5Mod:Dialogue"

    # grep page BODIES for a pattern, printing matching lines with context
    python tools/misc/uesp_lookup.py --grep "fAIGreetingTimer" --title-filter "Tes5Mod|Skyrim"
"""
import argparse
import bz2
import glob
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
#: Dump search locations; the newest `uespwiki-*-current.xml*` across both wins.
DUMP_DIRS = (os.path.join(ROOT, 'docs', 'reference'), os.path.join(ROOT, 'references', 'UESP'))
NS = '{http://www.mediawiki.org/xml/export-0.11/}'


def _reconfigure_stdout():
    """The wiki text is full of arrows, dashes and accented names, and the
    Windows console defaults to cp1252 — printing any of them raised
    UnicodeEncodeError and killed the search mid-result.  Force UTF-8 and
    replace anything the terminal still cannot render."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8', errors='replace')
        except (AttributeError, ValueError):
            pass


def find_dump():
    """Newest UESP wiki XML dump (.xml or .xml.bz2) across DUMP_DIRS, or ''."""
    hits = []
    for folder in DUMP_DIRS:
        hits += glob.glob(os.path.join(folder, 'uespwiki-*-current.xml*'))
    return max(hits, default='')


def open_dump(path):
    """Opens a dump as UTF-8 text, decompressing a .bz2 one."""
    if path.endswith('.bz2'):
        return bz2.open(path, 'rt', encoding='utf-8', errors='replace')
    return open(path, encoding='utf-8', errors='replace')


def pages(path):
    """Yield (title, text) streaming, clearing elements as we go."""
    ns = None
    for event, elem in ET.iterparse(open_dump(path), events=('start', 'end')):
        if ns is None and event == 'start':
            m = re.match(r'\{.*\}', elem.tag)
            ns = m.group(0) if m else ''
        if event == 'end' and elem.tag == f'{ns}page':
            title = elem.findtext(f'{ns}title') or ''
            text = ''
            rev = elem.find(f'{ns}revision')
            if rev is not None:
                text = rev.findtext(f'{ns}text') or ''
            yield title, text
            elem.clear()


def print_page(dump, wanted):
    """Prints page `wanted`'s wikitext; whether the dump had it."""
    for title, text in pages(dump):
        if title.lower() == wanted.lower():
            print(f'=== {title} ===')
            print(text)
            return True
    return False


def print_grep(title, text, pattern, tfilt, context):
    """Prints `title`'s first matching body lines with context; 1 when it matched."""
    if tfilt and not tfilt.search(title):
        return 0
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if pattern.search(line):
            lo = max(0, i - context)
            hi = min(len(lines), i + context + 1)
            print(f'--- {title}:{i+1} ---')
            for l in lines[lo:hi]:
                print('   ', l[:200])
            return 1
    return 0


def scan(dump, args, find, grep, tfilt):
    """Prints titles matching `find` or bodies matching `grep`, up to --limit."""
    n = 0
    for title, text in pages(dump):
        if find and find.search(title):
            print(title)
            n += 1
        elif grep:
            n += print_grep(title, text, grep, tfilt, args.context)
        if n >= args.limit:
            break


def main():
    """Parses argv, then prints the requested page, titles, or body matches."""
    ap = argparse.ArgumentParser()
    ap.add_argument('--dump', help='explicit dump path (.xml or .xml.bz2)')
    ap.add_argument('--find', help='regex over page TITLES')
    ap.add_argument('--page', help='exact page title to print')
    ap.add_argument('--grep', help='regex over page BODIES')
    ap.add_argument('--title-filter', help='only grep pages whose title matches')
    ap.add_argument('--context', type=int, default=2)
    ap.add_argument('--limit', type=int, default=40)
    args = ap.parse_args()
    _reconfigure_stdout()

    dump = args.dump or find_dump()
    if not os.path.exists(dump):
        sys.exit('dump not found: %s (searched %s)' % (dump, ' and '.join(DUMP_DIRS)))

    find = re.compile(args.find, re.I) if args.find else None
    grep = re.compile(args.grep, re.I) if args.grep else None
    tfilt = re.compile(args.title_filter, re.I) if args.title_filter else None

    if args.page:
        if not print_page(dump, args.page):
            sys.exit(f'page not found: {args.page}')
    else:
        scan(dump, args, find, grep, tfilt)


if __name__ == '__main__':
    main()
