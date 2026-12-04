---
id: getfactionrank
title: GetFactionRank
source_url: https://ck.uesp.net/wiki/GetFactionRank
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 3
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: getfactionrankdifference
  text: GetFactionRankDifference
- target_id: getinfaction
  text: GetInFaction
- target_id: modfactionrank
  text: ModFactionRank
---

**Syntax:**

```
[ActorID.]GetFactionRank FactionID
```

**Example:**

```
GetFactionRank CompanionsFaction
```

Returns the actor's rank in the faction. If the actor isn't in the faction, or if the run-on reference isn't actually an actor, then this returns *-1*.

## See Also

[[getfactionrankdifference|GetFactionRankDifference]]
[[getinfaction|GetInFaction]]
[[modfactionrank|ModFactionRank]]
[SetFactionRank](/w/index.php?title=SetFactionRank&action=edit&redlink=1)

### Papyrus Version

[Actor.GetFactionRank (Papyrus)](/wiki/Actor.GetFactionRank_(Papyrus))

