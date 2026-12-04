---
id: locking-and-unlocking-doors
title: Locking and Unlocking Doors
source_url: https://ck.uesp.net/wiki/Locking_and_Unlocking_Doors
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 1
  title: Locking
  anchor: '#locking'
- level: 1
  title: Unlocking
  anchor: '#unlocking'
- level: 1
  title: Passing through locked doors
  anchor: '#passing-through-locked-doors'
- level: 1
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: getlocklevel-objectreference
  text: GetLockLevel - ObjectReference
- target_id: islocked-objectreference
  text: IsLocked - ObjectReference
- target_id: getlocked
  text: GetLocked
- target_id: getlocklevel
  text: GetLockLevel
- target_id: lock
  text: Lock
- target_id: unlock
  text: Unlock
---

Actors can lock and unlock owned doors on their own.

# Locking

The normal process of getting actors to lock doors is as follows:

- Interior cells can be assigned a "Lock List" -- a form list of base actors.
- When owned doors load, they relock themselves if they are part of a cell with a Lock List.
- When an actor leaves a cell, if he is in the cell’s Lock List AND was the only actor on the list in that cell, lock all the owned load doors.
- When a movement procedure starts up that would take an actor out of a cell, if the actor is the last one in the cell’s Lock List, set the cell to a new state which is basically the “Shoo” state. When a cell is in this state, the actor will do the “time for you to leave” interrupt behavior if he detects the player in the cell. As soon as the actor leaves and locks the doors, the cell goes into the “Private” state where it is trespassing to enter it.

We also have a [LockDoors](/wiki/LockDoors_(Procedure)) procedure which allows a package to lock owned doors as needed.

# Unlocking

Actors can unlock doors with the [UnlockDoors Procedure](/wiki/UnlockDoors_(Procedure)).

# Passing through locked doors

Actors other than the player do not need to unlock load doors to travel through them. But they need to be the owner, or be a member of the owning faction, or have the key in their inventory. Otherwise their AI package will not start.

# See Also

- [[getlocklevel-objectreference|GetLockLevel - ObjectReference]]
- [[islocked-objectreference|IsLocked - ObjectReference]]
- [Lock - ObjectReference](/wiki/Lock_-_ObjectReference)
- [LockDoors Procedure](/wiki/LockDoors_(Procedure))
- [SetLockLevel - ObjectReference](/wiki/SetLockLevel_-_ObjectReference)
- [UnlockDoors Procedure](/wiki/UnlockDoors_(Procedure))
- [UnlockOwnedDoorsInCell - Actor](/wiki/UnlockOwnedDoorsInCell_-_Actor)

- [[getlocked|GetLocked]] console command.
- [[getlocklevel|GetLockLevel]] console command.
- [[lock|Lock]] console command.
- [[unlock|Unlock]] console command.

