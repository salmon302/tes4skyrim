---
id: getwarmthrating-actor
title: GetWarmthRating - Actor
source_url: https://ck.uesp.net/wiki/GetWarmthRating_-_Actor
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

**Member of:** [[actor-script|Actor Script]] *(Requires SSE 1.5.3)*

Obtains the actor's current "warmth rating" (taking into account what they have equipped)

## Syntax

```
float Function GetWarmthRating() native
```

## Parameters

None

## Return Value

The current "warmth rating" of the actor.

## Examples

```
float playersWarmth = Game.GetPlayer().GetWarmthRating()
float benorsWarmth = BenorActor.GetWarmthRating()
if (playersWarmth > benorsWarmth)
  Debug.Trace("The player is dressed better for cold weather than Benor is")
endIf
```

## See Also

- [GetWarmthRating - Armor](/wiki/GetWarmthRating_-_Armor)
- [GetWarmthRating - Light](/wiki/GetWarmthRating_-_Light)
- [[actor-script|Actor Script]]

