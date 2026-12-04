---
id: isdead-actor
title: IsDead - Actor
source_url: https://ck.uesp.net/wiki/IsDead_-_Actor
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

Is this actor currently dead?

## Syntax

```
bool Function IsDead() native
```

## Parameters

None.

## Return Value

Whether this actor is currently dead or not.

## Examples

```
; Is Sally currently dead?
bool sallyIsDead = Sally.IsDead()
```

## See Also

- [[actor-script|Actor Script]]

