---
id: isplayerexpelled-faction
title: IsPlayerExpelled - Faction
source_url: https://ck.uesp.net/wiki/IsPlayerExpelled_-_Faction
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
outbound_links: []
---

**Member of:** [Faction Script](/wiki/Faction_Script)

Checks to see if the player is expelled from this faction.

## Syntax

```
bool Function IsPlayerExpelled() native
```

## Parameters

None.

## Return Value

Whether the player is expelled from this faction or not.

## Examples

```
; Is the player expelled from the CoolKids faction?
bool expelled = CoolKidsProperty.IsPlayerExpelled()
```

## See Also

- [Faction Script](/wiki/Faction_Script)
- [SetPlayerExpelled - Faction](/wiki/SetPlayerExpelled_-_Faction)

