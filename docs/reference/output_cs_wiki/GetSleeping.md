---
id: getsleeping
title: GetSleeping
source_url: https://ck.uesp.net/wiki/GetSleeping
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
- target_id: ispcsleeping
  text: IsPCSleeping
- target_id: actor-script
  text: Actor Script
- target_id: getsleepstate-actor
  text: GetSleepState - Actor
---

## Syntax

```
 ActorID.GetSleeping
```

## Return Value

The actor's current sleep state.

- 0 - Not sleeping
- 1 - Loading sleeping idle
- 2 - Getting ready to sleep
- 3 - Is sleeping
- 4 - Getting ready to wake up

## Notes

- This will return the player's sleeping animation state as well, which is not normally used. If you are trying to determine if the player is sleeping by using a bed or similar, use [[ispcsleeping|IsPCSleeping]] instead.

## See Also

- [[actor-script|Actor Script]]
- [[getsleepstate-actor|GetSleepState - Actor]]
- [[ispcsleeping|IsPCSleeping]]

