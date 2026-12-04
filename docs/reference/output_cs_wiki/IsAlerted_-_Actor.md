---
id: isalerted-actor
title: IsAlerted - Actor
source_url: https://ck.uesp.net/wiki/IsAlerted_-_Actor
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

Is this actor currently [alerted](/wiki/Category:Detection#Definitions)?

## Syntax

```
bool Function IsAlerted() native
```

## Parameters

None.

## Return Value

Whether this actor is currently alerted or not.

## Examples

```
; Is Nate currently alerted?
bool nateIsAlerted = Nate.IsAlerted()
```

## See Also

- [[actor-script|Actor Script]]
- [SetAlert - Actor](/wiki/SetAlert_-_Actor)

