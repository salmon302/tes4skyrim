---
id: getcurrentaiprocedure
title: GetCurrentAIProcedure
source_url: https://ck.uesp.net/wiki/GetCurrentAIProcedure
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: getcurrentaipackage
  text: GetCurrentAIPackage
- target_id: getiscurrentpackage
  text: GetIsCurrentPackage
---

Identifies an actor's current AI procedure, and returns the number representing that procedure's type. Valid procedure numbers range from 0 to 54; the value -1 is returned for invalid procedures, and for actors with no AI process.

**Syntax:**

```
[ActorID.]GetCurrentAIProcedure
```

The actor's run-once package is checked first. These are the temporary packages the engine gives an actor to react to something, such as watching a fight or fleeing. If there is none, the actor's current package is used. The procedure the package is currently on is then converted to one of the numbers below.

The numbers match the [Fallout 3 / New Vegas table](https://geck.uesp.net/wiki/GetCurrentAIProcedure). The game executable contains no names for them, so the names below are the Fallout 3 names.

| Number | Procedure |
| --- | --- |
| -1 | Any procedure with no number, including every package made in the Creation Kit (see Notes) |
| 0 | TRAVEL. Also returned for a reference that is not an actor, or an actor with no AI process or no package. |
| 1 | ACTIVATE |
| 2 | ACQUIRE |
| 3 | WAIT |
| 4 | DIALOGUE |
| 5 | GREET |
| 6 | GREET\_DEAD |
| 7 | WANDER |
| 8 | SLEEP |
| 9 | OBSERVE\_COMBAT |
| 10 | EAT |
| 11 | FOLLOW |
| 12 | ESCORT |
| 14 | ALARM |
| 15 | PURSUE |
| 16 | FLEE |
| 17 | DONE |
| 18 | YIELD |
| 19 | TRAVEL\_TARGET |
| 20 | CREATE\_FOLLOW |
| 21 | GET\_UP |
| 22 | MOUNT\_HORSE |
| 23 | DISMOUNT\_HORSE |
| 24 | DO\_NOTHING |
| 27 | ACCOMPANY |
| 28 | USE\_ITEM\_AT |
| 29 | SANDMAN |
| 30 | WAIT\_AMBUSH |
| 31 | SURFACE |
| 32 | WAIT\_FOR\_SPELL |
| 33 | CHOOSE\_CAST |
| 34 | FLEE\_NON\_COMBAT |
| 35 | REMOVE\_WORN\_ITEMS |
| 36 | SEARCH |
| 37 | CLEAR\_MOUNT\_POSITION |
| 39 | AVOID\_AREA |
| 40 | UNEQUIP\_ARMOR |
| 41 | PATROL |
| 42 | USE\_WEAPON |
| 43 | DIALOGUE\_ACTIVATE |
| 44 | GUARD |
| 45 | SANDBOX |
| 46 | USE\_IDLE\_MARKER |
| 47 | TAKE\_BACK\_ITEM |
| 48 | SITTING |
| 49 | MOVEMENT\_BLOCKED |
| 50 | CANNIBAL\_FEED |

## Notes

- Packages made in the Creation Kit are all Package or Package Template types, and both are mapped to -1 while running, then 17 (DONE) once the package has stepped past its only procedure. On most NPCs this function returns -1. Other numbers come from the engine's run-once packages and from the older built-in package types.
- 0 does not always mean TRAVEL. It is also returned for a reference that is not an actor, an actor with no AI process, and an actor with no package. Actors with no AI process return 0, not -1.
- 13 (COMBAT), 25, 26 and 38 are never returned.
- During a sandbox package the number shows what the actor is doing: 45 SANDBOX, 48 SITTING, 8 SLEEP, 10 EAT, 7 WANDER, 46 USE\_IDLE\_MARKER, 21 GET\_UP or 0 TRAVEL.
- An actor watching a nearby fight returns 9 (OBSERVE\_COMBAT). [[getcurrentaipackage|GetCurrentAIPackage]] returns 9 (Spectator) for the same actor.
- Always returns 0 in the Creation Kit's condition preview.
- Checked against SkyrimSE.exe 1.7.104.0 (Anniversary Edition) by disassembly and in game. Other versions, including Legendary Edition, have not been checked.

## See Also

- [[getcurrentaipackage|GetCurrentAIPackage]]
- [[getiscurrentpackage|GetIsCurrentPackage]]

