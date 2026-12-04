---
id: isghost-actor
title: IsGhost - Actor
source_url: https://ck.uesp.net/wiki/IsGhost_-_Actor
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
---

**Member of:** [[actor-script|Actor Script]]

Is this actor currently flagged as a ghost?

## Syntax

```
bool Function IsGhost() native
```

## Parameters

None.

## Return Value

Whether this actor is currently a ghost or not.

## Examples

```
; Is Christmas past a ghost?
bool christmasPastIsGhost = ChristmasPast.IsGhost()
```

## See Also

- [[actor-script|Actor Script]]
- [SetGhost - Actor](/wiki/SetGhost_-_Actor)

