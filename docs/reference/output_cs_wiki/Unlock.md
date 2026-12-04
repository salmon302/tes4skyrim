---
id: unlock
title: Unlock
source_url: https://ck.uesp.net/wiki/Unlock
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Description
  anchor: '#description'
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Examples
  anchor: '#examples'
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Reference
  anchor: '#reference'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: getlocked
  text: GetLocked
- target_id: getlocklevel
  text: GetLockLevel
- target_id: lock
  text: Lock
- target_id: locking-and-unlocking-doors
  text: Locking and Unlocking Doors
---

## Description

The **Unlock** script function unlocks locks.

## Syntax

```
[DoorRef.]Unlock
```

## Examples

```
DoorRef01.Unlock
```

Unlocks DoorRef01.

## Notes

- Player will have access regardless of lock level or previously being locked out.

## See Also

- [[getlocked|GetLocked]] console command.
- [[getlocklevel|GetLockLevel]] console command.
- [[lock|Lock]] console command.

## Reference

None provided.

## Papyrus Version

- [[locking-and-unlocking-doors|Locking and Unlocking Doors]] tutorial.
- [Lock - ObjectReference](/wiki/Lock_-_ObjectReference)

