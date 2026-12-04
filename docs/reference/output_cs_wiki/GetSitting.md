---
id: getsitting
title: GetSitting
source_url: https://ck.uesp.net/wiki/GetSitting
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Bugs
  anchor: '#bugs'
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: getsitstate-actor
  text: GetSitState - Actor
- target_id: isinfurniturestate
  text: IsInFurnitureState
- target_id: isonmount-actor
  text: IsOnMount - Actor
- target_id: isridingmount
  text: IsRidingMount
---

**Syntax:**

```
 ActorID.GetSitting
```

Returns a value based on the actor's current sitting state:

:   0 - Not sitting
:   1 - Loading sitting idle
:   2 - Getting ready to sit
:   3 - Is sitting
:   4 - Getting ready to stand up
:   11 - Loading horse mount idle
:   12 - Getting ready to mount
:   13 - Is sitting on horse
:   14 - Getting ready to dismount

NOTE: This function will not return 1 or 11 if used on the player.

## Bugs

:   :   |  |  |
        | --- | --- |
        | [Achtung.png](/wiki/File:Achtung.png) | This condition function may not always return 11 through 14, and its Papyrus companion [[getsitstate-actor|GetSitState - Actor]] returns only 0 through 4. As of version 1.6, other condition functions for determining mount state were added instead. |

## Notes

GetSitting will never return 1 if an actor is sleeping in a bed or leaning on a wall. If you want to check whether an NPC (or the player) has entered a piece of furniture, and is currently in the Idle-animation state of this furniture, use [[isinfurniturestate|IsInFurnitureState]].

## See Also

- [[getsitstate-actor|GetSitState - Actor]]
- [[isonmount-actor|IsOnMount - Actor]]
- [[isridingmount|IsRidingMount]]

