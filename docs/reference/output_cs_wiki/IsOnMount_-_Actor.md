---
id: isonmount-actor
title: IsOnMount - Actor
source_url: https://ck.uesp.net/wiki/IsOnMount_-_Actor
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
- target_id: isridingmount
  text: IsRidingMount
---

**Member of:** [[actor-script|Actor Script]] *(Requires 1.6)*

Is the actor on a mount?

## Syntax

```
bool Function IsOnMount() native
```

## Parameters

None.

## Return Value

Whether this actor is on a mount or not.

## Examples

```
; Is Nate on a mount?
bool nateOnMount = Nate.IsOnMount()
```

## See Also

- [[actor-script|Actor Script]]
- [[isridingmount|IsRidingMount]]

