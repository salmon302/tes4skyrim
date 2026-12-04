---
id: getsleepstate-actor
title: GetSleepState - Actor
source_url: https://ck.uesp.net/wiki/GetSleepState_-_Actor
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
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: actor-script
  text: Actor Script
- target_id: getsleeping
  text: GetSleeping
- target_id: ispcsleeping
  text: IsPCSleeping
---

**Member of:** [[actor-script|Actor Script]]

Gets this actor's sleep state.

## Syntax

```
int Function GetSleepState() native
```

## Parameters

None.

## Return Value

The actor's current sleep state.

The following values are returned:

- 0 - Not sleeping
- 2 - Not sleeping, wants to sleep
- 3 - Sleeping
- 4 - Sleeping, wants to wake

## Examples

```
; Is the actor sleeping?
if (Sleepy.GetSleepState() == 3)
  Debug.Trace("Sleepy is sleeping!")
endIf
```

## Notes

- [[getsleeping|GetSleeping]] also has a return value of 1 when the actor is loading the sleep idle. This return value is not documented for this function.
- It is undocumented whether this function will work on the player. Exercise caution and update this page with the results of any tests. You may need to use [[ispcsleeping|IsPCSleeping]] instead.
  - This function will return 3 when the player is using a furniture marker that causes the player to play any of the IdleBed\* Anim Events. If this is a furniture marker with a Sit marker, GetSitState() will return 2 (Not sitting, wants to sit) until the player completely lays down, at which point GetSitState() will return 0 and GetSleepState() will return 3.

## See Also

- [[actor-script|Actor Script]]
- [[getsleeping|GetSleeping]]
- [[ispcsleeping|IsPCSleeping]]

