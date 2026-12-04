---
id: getsitstate-actor
title: GetSitState - Actor
source_url: https://ck.uesp.net/wiki/GetSitState_-_Actor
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
- target_id: actor-script
  text: Actor Script
- target_id: getsitting
  text: GetSitting
- target_id: isonmount-actor
  text: IsOnMount - Actor
- target_id: isridingmount
  text: IsRidingMount
---

**Member of:** [[actor-script|Actor Script]]

Gets this actor's sit state.

## Syntax

```
int Function GetSitState() native
```

## Parameters

None.

## Return Value

The actor's current sit state.

The following values are returned:

- 4: Sitting, wants to stand
- 3: Sitting
- 2: Not sitting, wants to sit
- 0: Not sitting

## Examples

```
; Is the actor sitting?
if (Sleepy.GetSitState() != 0)
  Debug.Trace("Sleepy is sitting (or wants to sit, or wants to get up)!")
endIf
```

## See Also

- [[actor-script|Actor Script]]
- [[getsitting|GetSitting]]
- [[isonmount-actor|IsOnMount - Actor]]
- [[isridingmount|IsRidingMount]]

