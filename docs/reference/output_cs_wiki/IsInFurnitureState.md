---
id: isinfurniturestate
title: IsInFurnitureState
source_url: https://ck.uesp.net/wiki/IsInFurnitureState
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Return Value
  anchor: '#return-value'
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: actor-script
  text: Actor Script
- target_id: getsleepstate-actor
  text: GetSleepState - Actor
- target_id: ispcsleeping
  text: IsPCSleeping
- target_id: getsitting
  text: GetSitting
---

## Syntax

```
 ActorID.IsInFurnitureState
```

## Return Value

Returns 1 if the specified actor is currently in the selected furniture state.

- Lay
- Lean
- Sit

## Notes

GetSitting will never return 1, if an actor is sleeping in a bed or leaning on a wall. If you want to check whether an NPC (or the player) has entered a piece of furniture, and is currently in the Idle-animation state of this furniture, use this function

## See Also

- [[actor-script|Actor Script]]
- [[getsleepstate-actor|GetSleepState - Actor]]
- [[ispcsleeping|IsPCSleeping]]
- [[getsitting|GetSitting]]

