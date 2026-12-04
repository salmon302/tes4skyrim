---
id: lock
title: Lock
source_url: https://ck.uesp.net/wiki/Lock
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
  title: Example
  anchor: '#example'
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: getlocked
  text: GetLocked
- target_id: getlocklevel
  text: GetLockLevel
- target_id: unlock
  text: Unlock
- target_id: locking-and-unlocking-doors
  text: Locking and Unlocking Doors
---

## Description

Lock changes the lock level of door or container.

- **Lock** or **Lock 0** will lock it but NOT change the lock level.
- **Lock 1-255** will lock it AND change the lock level. The values to use are:
  - 1 = Novice
  - 25 = Apprentice
  - 50 = Adept
  - 75 = Expert
  - 100 = Master
  - 255 = Requires Key

## Syntax

```
[DoorRef.]Lock Level
```

## Example

```
Door01.Lock 75     ;Locks the door, setting its lock level to Expert.
```

## See Also

- [[getlocked|GetLocked]] console command.
- [[getlocklevel|GetLockLevel]] console command.
- [[unlock|Unlock]] console command.

## Papyrus Version

- [[locking-and-unlocking-doors|Locking and Unlocking Doors]] tutorial.
- [Lock - ObjectReference](/wiki/Lock_-_ObjectReference)

