"""Converted escorts restart when the escorted target comes back in range.

Skyrim's Escort procedure never recovers once the escorted player strays far
enough, and EvaluatePackage does not restart a package that wins again (Jayred
Ice-Veins, SE02). The converter's TES4EscortWhenNear root runs Escort only while
GetWithinDistance(target, radius) holds and Waits otherwise, so the escort
starts fresh each time the target returns.
See: docs/commentary/tes5_import_package.md#escort-restarts-when-the-target-returns
"""

import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tes5_import.base import text_reader
from tes5_import.packages import escort_when_near as ewn
from tes5_import.packages.converter import PackContext, convert_PACK
from tes5_import.packages.templates import ESCORT, TRAVEL


def _subs(record: bytes):
    """(signature, payload) pairs of a packed record."""
    body, out, off = record[24:], [], 0
    while off < len(body):
        size = struct.unpack_from('<H', body, off + 4)[0]
        out.append((body[off:off + 4], body[off + 6:off + 6 + size]))
        off += 6 + size
    return out


def _escort_rec():
    return {'Signature': 'PACK', 'FormID': '00000E9D', 'EditorID': 'X',
            'PKDT.Type': '2', 'PKDT.Flags': '0', 'PTDT.Type': '0',
            'PTDT.Target': '00000014', 'PLDT.Type': '3', 'PLDT.Radius': '512'}


def test_root_is_stacked_escort_gated_on_distance_then_wait():
    """Escort gated on GetWithinDistance(input 11, input 15), then an open-ended Wait."""
    subs = _subs(ewn.escort_root_record(0x01000800))
    names = [p.rstrip(b'\0') for s, p in subs if s == b'PNAM' and len(p) != 4]
    assert names == [b'Escort', b'Wait']
    gates = [struct.unpack_from('<B3xfHHII', p) for s, p in subs if s == b'CTDA']
    assert [(g[0], g[2], g[4], g[5]) for g in gates] == [(0x08, 0x027F, 11, 15)]
    fnams = [struct.unpack('<I', p)[0] for s, p in subs if s == b'FNAM']
    assert fnams == [1, 0]


def test_root_declares_the_instance_inputs():
    """The root declares 12 inputs, version 8, and XNAM 22."""
    subs = _subs(ewn.escort_root_record(0x01000800))
    pkcu = next(p for s, p in subs if s == b'PKCU')
    assert struct.unpack('<III', pkcu) == (12, 0, 8)
    assert next(p for s, p in subs if s == b'XNAM') == bytes([22])


def test_escort_points_at_the_installed_root():
    """A TES4 Escort instances the installed root with all 12 inputs."""
    ewn.set_escort_template_fid(0x01000800)
    try:
        pkcu = next(p for s, p in _subs(convert_PACK(_escort_rec(), PackContext()))
                    if s == b'PKCU')
        assert struct.unpack('<III', pkcu)[:2] == (12, 0x01000800)
    finally:
        ewn.set_escort_template_fid(0)


def test_no_installed_root_falls_back_to_vanilla_escort():
    ewn.set_escort_template_fid(0)
    assert ewn.escort_template() is ESCORT


#: The quest FormID the fake plan owns this pack under.
_QUEST = 0x01035713


def _plan(aliases):
    """A minimal PackagePlan stand-in: this pack's quest and its ref aliases."""
    class Plan:
        owner_quest = {0x01000E9D: _QUEST}
        starts_disabled = set()

        def alias_of(self, quest, ref):
            return aliases.get((quest, ref))

        def greet_quest(self, *args):
            return None
    return Plan()


def _converted_subs(rec, ctx):
    """convert_PACK output at load-order offset 1 with the installed escort root.

    The offset is what production runs under: every id then lands in the
    our-space FormIDs PackagePlan keys its alias table on, rather than the
    raw low-24 ids.
    """
    ewn.set_escort_template_fid(0x01000800)
    offset = text_reader.get_formid_index_offset()
    text_reader.set_formid_index_offset(1)
    try:
        return _subs(convert_PACK(rec, ctx))
    finally:
        ewn.set_escort_template_fid(0)
        text_reader.set_formid_index_offset(offset)


def _target_payload(rec, ctx):
    """The converted Target payload (type, value, count)."""
    pt = next(p for s, p in _converted_subs(rec, ctx) if s == b'PTDA')
    return struct.unpack('<iIi', pt)


def test_carried_object_escort_becomes_travel_to_the_destination():
    """PTDT.Type=1 non-actor base with no placement: Travel to the PLDT destination.

    The carrier walks to the destination alone; arrival ends the package and
    fires its OnPackageEnd script. The escortee may never be the runner itself
    (its own alias or PTDA type 6 Self): Skyrim's Escort with escortee == owner
    reads distance 0, below Escort's Follower Min Distance, and parks.
    """
    rec = dict(_escort_rec(), **{'PTDT.Type': '1', 'PTDT.Target': '0002229B',
                                 'PLDT.Type': '0', 'PLDT.Location': '00036639',
                                 'PLDT.Radius': '0'})
    subs = _converted_subs(rec, PackContext(base_sig={0x2229B: 'INGR'}))
    pkcu = next(p for s, p in subs if s == b'PKCU')
    assert struct.unpack('<III', pkcu)[1] == TRAVEL.formid
    pldt = next(p for s, p in subs if s == b'PLDT')
    assert struct.unpack('<iIi', pldt) == (0, 0x01036639, 0), \
        "the record's PLDT destination, remapped into our id space"
    assert not [p for s, p in subs if s == b'PTDA'], 'no escortee at all'


def test_object_escort_collapses_a_sole_placed_reference_to_its_alias():
    """One placement of the object base IS the escortee, routed like a specific reference."""
    rec = dict(_escort_rec(), **{'PTDT.Type': '1', 'PTDT.Target': '0002229B'})
    ctx = PackContext(plan=_plan({(_QUEST, 0x0102229B): 7}),
                      base_placements={0x2229B: [(0x0102229B, 0x0004CE5C)]})
    subs = _converted_subs(rec, ctx)
    pkcu = next(p for s, p in subs if s == b'PKCU')
    assert struct.unpack('<III', pkcu)[1] == 0x01000800, 'still an escort'
    pt = next(p for s, p in subs if s == b'PTDA')
    assert struct.unpack('<iIi', pt) == (4, 7, 0)


def test_a_specific_reference_escort_target_is_unchanged():
    """Type-0 targets (player, NPC refs) keep routing exactly as before."""
    ctx = PackContext(plan=_plan({(_QUEST, 0x00000014): 0}))
    assert _target_payload(_escort_rec(), ctx) == (4, 0, 0)
