---
id: getfactionrelation
title: GetFactionRelation
source_url: https://ck.uesp.net/wiki/GetFactionRelation
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: getfactionreaction-actor
  text: GetFactionReaction - Actor
---

**GetFactionRelation** returns the faction relation between two actors.

## Syntax

```
GetFactionRelation TargetActorRef
```

Returns value based on Friend/Ally/Neutral/Enemy relationship with TargetActorRef:

- 0 = Neutral
- 1 = Enemy
- 2 = Ally
- 3 = Friend

## Papyrus Version

[[getfactionreaction-actor|GetFactionReaction - Actor]]

