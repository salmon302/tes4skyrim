# docs/plans/formid_stability.md — a shipped-id registry for derive_formid

**Status: PLAN** -- designed, not yet built. Requires user approval; implementation is a separate task.

## The class defect

`tes5_import/base/writer.py` `derive_formid` resolves a hash-slot collision by rehashing against a
taken-set that grows in phase order (writer.py:889-937): a key derived earlier can occupy the
probe-0 slot a later key would use, pushing the later key through its salted rehash. The docstring
claimed "same id ... regardless of what else changed"; measured 2026-12-03, that is false for
additions across phases:

- adding 129 force-greet latch GLOBs (site `GLOB`, PACK phase) claimed probe-0 slot `0x00CB699E`
  — the record occupying it was the new `GLOB TES4PackDone_01474C`;
- the pre-existing `LAVA_REFR` for cell `0103F5C8` (`lava_placement.py`, keyed on the authored cell
  FormID) hashes to that same slot in a later phase and had to rehash to `0x006F63EC`;
- `esm_diff` pre-fix vs post-fix: WRLD `+1 REFR 016F63EC / - REFR 01CB699E`, content byte-identical
  (world 0103F551, cell 0103F5C8, base `TES4LavaSurface`, pos 38912/75776/0).

The mechanism is cross-site (GLOB vs LAVA_REFR), so any site against any other. The mitigation now
in tree covers this change only: `writer.defer_derivation` allocates generator additions last, so a
colliding new key rehashes itself. The residual class — a new key inside an existing site's
allocation window — is caught only by the end-to-end drift gate (`tools/esm/esm_diff.py` against the
shipped output).

## The registry design

- `derive_formid` consults a persisted `(site, key) -> fid` baseline FIRST: a registered key returns
  its shipped id before any hashing runs, so no addition anywhere can move it.
- Seeded from the currently shipped output ids; **append-only**: new entries are recorded as they
  allocate, nothing already recorded is ever rewritten.
- A bump procedure beside `FORMID_SCHEME_VERSION`: renumbering stays an explicit, visible decision;
  a bump regenerates the baseline and is save-breaking by definition.
- Third-party mods get the same protection from a machine-local registry beside `output/`, at the
  cost of cross-machine byte-reproducibility (each machine's registry differs); our own plugins keep
  a checked-in registry and remain fully reproducible.
