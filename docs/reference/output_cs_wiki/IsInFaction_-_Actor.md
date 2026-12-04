---
id: isinfaction-actor
title: IsInFaction - Actor
source_url: https://ck.uesp.net/wiki/IsInFaction_-_Actor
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
- target_id: getfactionrank-actor
  text: GetFactionRank - Actor
---

**Member of:** [[actor-script|Actor Script]]

Returns whether this actor is a member of the specified faction or not.

## Syntax

```
bool Function IsInFaction(Faction akFaction) native
```

## Parameters

- akFaction: The [Faction](/wiki/Faction_Script) to check.

## Return Value

Whether the actor is a member of the specified faction or not.

## Examples

```
; Is the guard in the rift faction?
if Guard.IsInFaction(RiftFaction)
  Debug.Trace("Guard is in the rift faction")
endIf
```

## Notes

- This function will return `False` for an Actor that has a rank of `-1` despite being listed in the Faction.

## See Also

- [[actor-script|Actor Script]]
- [[getfactionrank-actor|GetFactionRank - Actor]]
- [ModFactionRank - Actor](/wiki/ModFactionRank_-_Actor)
- [SetFactionRank - Actor](/wiki/SetFactionRank_-_Actor)
- [RemoveFromFaction - Actor](/wiki/RemoveFromFaction_-_Actor)

