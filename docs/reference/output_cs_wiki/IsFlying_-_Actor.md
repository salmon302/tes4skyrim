---
id: isflying-actor
title: IsFlying - Actor
source_url: https://ck.uesp.net/wiki/IsFlying_-_Actor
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
- target_id: getflyingstate-actor
  text: GetFlyingState - Actor
---

**Member of:** [[actor-script|Actor Script]]

Returns if this actor is currently flying or not.

## Syntax

```
bool Function IsFlying() native
```

## Parameters

None.

## Return Value

Whether this actor is flying or not.

## Examples

```
; Is the pig flying?
Actor Pig = Pig_Alias.GetReference() as Actor
if (Pig.IsFlying())
  Debug.Trace("Pigs are flying! Better check your stocks...")
endIf
```

## See Also

- [[actor-script|Actor Script]]
- [[getflyingstate-actor|GetFlyingState - Actor]]

