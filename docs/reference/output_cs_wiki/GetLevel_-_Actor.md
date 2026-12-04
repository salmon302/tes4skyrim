---
id: getlevel-actor
title: GetLevel - Actor
source_url: https://ck.uesp.net/wiki/GetLevel_-_Actor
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
---

**Member of:** [[actor-script|Actor Script]]

Gets the actor's current level.

## Syntax

```
int Function GetLevel() native
```

## Parameters

None.

## Return Value

The actor's current level.

## Examples

```
; Print a message if Bob is higher level than the player
if (Bob.GetLevel() > Game.GetPlayer().GetLevel())
  Debug.Trace("Bob is higher level than the player!")
endIf
```

## Notes

- When called on the player, current level is literal. If you have leveled up but have yet to go into the perk menu screen, this will still return your level seen in the HUD. To clarify, if you have accumulated tons of experience which would invoke several level ups but have not gone into the perk menu, this function will not display the level you WOULD BE if you did.

## See Also

- [[actor-script|Actor Script]]

