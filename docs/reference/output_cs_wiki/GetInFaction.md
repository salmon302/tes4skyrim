---
id: getinfaction
title: GetInFaction
source_url: https://ck.uesp.net/wiki/GetInFaction
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Note
  anchor: '#note'
- level: 3
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: getfactionrank
  text: GetFactionRank
---

**Syntax:**

```
[ActorID.]GetInFaction FactionID
```

**Example:**

```
GetInFaction CompanionsFaction
```

Returns 1 if the calling actor is a member of the specified faction.

## See Also

[[getfactionrank|GetFactionRank]]

## Note

This console command works if used in Console, but doesn't work if used as Condition (for example, as a condition for a Message Box).

### Papyrus Version

[Actor.IsInFaction (Papyrus)](/wiki/Actor.IsInFaction_(Papyrus))

