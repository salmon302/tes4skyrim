---
id: getcurrentaipackage
title: GetCurrentAIPackage
source_url: https://ck.uesp.net/wiki/GetCurrentAIPackage
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Notes
  anchor: '#notes'
outbound_links:
- target_id: escort-procedure
  text: Escort
- target_id: eat-procedure
  text: Eat
- target_id: sleep-procedure
  text: Sleep
- target_id: activate-procedure
  text: Activate
- target_id: wander-procedure
  text: Wander
- target_id: travel-procedure
  text: Travel
- target_id: usemagic-procedure
  text: UseMagic
- target_id: useweapon-procedure
  text: UseWeapon
- target_id: guard-procedure
  text: Guard
- target_id: sandbox-procedure
  text: Sandbox
- target_id: patrol-procedure
  text: Patrol
- target_id: getvampirefeed
  text: GetVampireFeed
- target_id: getcannibal
  text: GetCannibal
- target_id: getcurrentaiprocedure
  text: GetCurrentAIProcedure
---

Identifies an actor's current AI package, and returns a number representing that package's type.

**Syntax:**

```
[ActorID.]GetCurrentAIPackage
```

The actor's run-once package is checked first. These are the temporary packages the engine gives an actor to react to something, such as watching a fight or fleeing. If there is none, the actor's current package is used.

The number returned is **not** the package type number. The engine converts the type with a fixed table, shown below. The values were read from SkyrimSE.exe and checked in game. There is some overlap between package types and [procedure](/wiki/Category:Procedures) types, given that procedures have only recently been made configurable; some package types exist just to execute a basic procedure.

Return values

| Number | Type | Package type number |
| --- | --- | --- |
| -1 | Find2, Package, Package Template, and any type above 31 | 17, 18, 19, 32+ |
| 0 | Find. Also returned for a reference that is not an actor, or an actor with no AI process or no package. | 0 |
| 1 | Follow | 1 |
| 2 | [Escort](/wiki/Escort_(Procedure)) | 2 |
| 3 | [Eat](/wiki/Eat_(Procedure)) | 3 |
| 4 | [Sleep](/wiki/Sleep_(Procedure)) | 4 |
| 6 | In-Game Dialogue | 28 |
| 7 | [Activate](/wiki/Activate_(Procedure)) | 20 |
| 8 | Alarm | 21 |
| 9 | Spectator | 24 |
| 10 | Flee | 22 |
| 11 | Trespass | 23 |
| 12 | React to Dead | 25 |
| 13 | [Wander](/wiki/Wander_(Procedure)) | 5 |
| 14 | [Travel](/wiki/Travel_(Procedure)) | 6 |
| 15 | Accompany | 7 |
| 16 | Use Item At | 8 |
| 17 | Ambush | 9 |
| 18 | Flee (not combat) | 10 |
| 19 | [UseMagic](/wiki/UseMagic_(Procedure)) | 11 |
| 21 | Get Up From Chair | 26 |
| 24 | Do Nothing | 27 |
| 28 | Surface | 29 |
| 29 | Search for Attacker | 30 |
| 32 | Avoid Player | 31 |
| 33 | [UseWeapon](/wiki/UseWeapon_(Procedure)) | 16 |
| 34 | Dialogue | 15 |
| 35 | [Guard](/wiki/Guard_(Procedure)) | 14 |
| 36 | [Sandbox](/wiki/Sandbox_(Procedure)) | 12 |
| 37 | [Patrol](/wiki/Patrol_(Procedure)) | 13 |

## Notes

- Packages made in the Creation Kit are all Package (18) or Package Template (19) types, so on most NPCs this function returns -1.
- 0 does not always mean Find. It is also returned for a reference that is not an actor, an actor with no AI process, and an actor with no package.
- To check for package types 37 and 38, use [[getvampirefeed|GetVampireFeed]] and [[getcannibal|GetCannibal]], respectively.
- Checked against SkyrimSE.exe 1.7.104.0 (Anniversary Edition) by disassembly and in game. Other versions, including Legendary Edition, have not been checked.
- See also [[getcurrentaiprocedure|GetCurrentAIProcedure]].

