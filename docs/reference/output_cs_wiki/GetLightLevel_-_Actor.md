---
id: getlightlevel-actor
title: GetLightLevel - Actor
source_url: https://ck.uesp.net/wiki/GetLightLevel_-_Actor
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

Get the light level of the actor

## Syntax

```
float Function GetLightLevel() native
```

## Parameters

None.

## Return Value

The light level of the actor. The value may be anywhere between 0 and 150.

## Examples

```
; Get Bob's light level
float fLightLevel = Bob.GetLightLevel()
```

## See Also

- [[actor-script|Actor Script]]

