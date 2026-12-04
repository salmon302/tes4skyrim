---
id: islocked-objectreference
title: IsLocked - ObjectReference
source_url: https://ck.uesp.net/wiki/IsLocked_-_ObjectReference
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Parameters
  anchor: '#parameters'
- level: 2
  title: Return Value
  anchor: '#return-value'
- level: 2
  title: Examples
  anchor: '#examples'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: locking-and-unlocking-doors
  text: Locking and Unlocking Doors
- target_id: getlocklevel-objectreference
  text: GetLockLevel - ObjectReference
- target_id: getlocked
  text: GetLocked
- target_id: getlocklevel
  text: GetLockLevel
- target_id: lock
  text: Lock
- target_id: unlock
  text: Unlock
---

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Checks to see if this object is currently locked. If no lock is attached, returns false.

## Syntax

```
bool Function IsLocked() native
```

## Parameters

None.

## Return Value

If this object is currently locked.

## Examples

```
; Is the door locked?
if (SecurityDoorProperty.IsLocked())
  Debug.Trace("The door is locked")
endIf
```

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)

- [[locking-and-unlocking-doors|Locking and Unlocking Doors]] tutorial.

- [[getlocklevel-objectreference|GetLockLevel - ObjectReference]]
- [Lock - ObjectReference](/wiki/Lock_-_ObjectReference)
- [LockDoors (Procedure)](/wiki/LockDoors_(Procedure))
- [SetLockLevel - ObjectReference](/wiki/SetLockLevel_-_ObjectReference)
- [UnlockDoors (Procedure)](/wiki/UnlockDoors_(Procedure))
- [UnlockOwnedDoorsInCell - Actor](/wiki/UnlockOwnedDoorsInCell_-_Actor)

- [[getlocked|GetLocked]] console command.
- [[getlocklevel|GetLockLevel]] console command.
- [[lock|Lock]] console command.
- [[unlock|Unlock]] console command.

