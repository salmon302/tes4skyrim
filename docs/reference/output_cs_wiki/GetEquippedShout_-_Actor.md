---
id: getequippedshout-actor
title: GetEquippedShout - Actor
source_url: https://ck.uesp.net/wiki/GetEquippedShout_-_Actor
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

Gets the actor's currently equipped shout.

## Syntax

```
Shout Function GetEquippedShout() native
```

## Parameters

None.

## Return Value

The [Shout](/wiki/Shout_Script) the actor currently has equipped.

## Examples

```
; Does the player have the dragon breath shout equipped?
if (Game.GetPlayer().GetEquippedShout() == DragonBreathShoutProperty)
  Debug.Trace("Player has dragon breath equipped")
endIf
```

## See Also

- [[actor-script|Actor Script]]
- [EquipShout - Actor](/wiki/EquipShout_-_Actor)

