---
id: getfactionrank-actor
title: GetFactionRank - Actor
source_url: https://ck.uesp.net/wiki/GetFactionRank_-_Actor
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
- target_id: isinfaction-actor
  text: IsInFaction - Actor
---

**Member of:** [[actor-script|Actor Script]]

Gets this actor's rank in the specified faction.

## Syntax

```
int Function GetFactionRank(Faction akFaction) native
```

## Parameters

- akFaction: The [Faction](/wiki/Faction_Script) to get this actor's rank in.

## Return Value

The actor's rank in the specified faction:

- **-2** if the Actor is not in the faction.
- **-1** if the Actor is in the faction, with a rank set to -1. By convention, this means they *may eventually* become a member of this faction.
- A non-negative number equal to the actor's rank in the faction.

## Examples

```
; Is the Jarl in the empire faction?
if (Jarl.GetFactionRank(EmpireFaction) >= 0)
  Debug.Trace("Jarl is in the empire faction")
endIf
```

## See Also

- [[actor-script|Actor Script]]
- [ModFactionRank - Actor](/wiki/ModFactionRank_-_Actor)
- [SetFactionRank - Actor](/wiki/SetFactionRank_-_Actor)
- [RemoveFromFaction - Actor](/wiki/RemoveFromFaction_-_Actor)
- [[isinfaction-actor|IsInFaction - Actor]]

