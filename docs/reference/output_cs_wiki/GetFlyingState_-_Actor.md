---
id: getflyingstate-actor
title: GetFlyingState - Actor
source_url: https://ck.uesp.net/wiki/GetFlyingState_-_Actor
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
- target_id: isflying-actor
  text: IsFlying - Actor
---

**Member of:** [[actor-script|Actor Script]]

Gets the current flying state of this actor.

## Syntax

```
int Function GetFlyingState() native
```

## Parameters

None

## Return Value

The current flying state of the actor, which may be one of the following:

- 0: Not flying
- 1: Taking off
- 2: Cruising
- 3: Hovering
- 4: Landing
- 5: Sitting (on a word wall/rock)

## Examples

```
; Is the dragon hovering?
if (Dragon.GetFlyingState() == 3)
  Debug.Trace("The dragon is currently hovering")
endIf
```

## See Also

- [[actor-script|Actor Script]]
- [[isflying-actor|IsFlying - Actor]]

