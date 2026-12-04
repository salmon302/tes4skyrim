---
id: gethighestrelationshiprank
title: GetHighestRelationshipRank
source_url: https://ck.uesp.net/wiki/GetHighestRelationshipRank
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: getrelationshiprank
  text: GetRelationshipRank
- target_id: getlowestrelationshiprank
  text: GetLowestRelationshipRank
- target_id: gethighestrelationshiprank-actor
  text: GetHighestRelationshipRank - Actor
---

**Syntax:**

```
[ActorID.]GetHighestRelationshipRank
```

**Example:**

```
GetHighestRelationshipRank
```

Returns the actor's highest defined relationship rank. (For list of ranks see [[getrelationshiprank|GetRelationshipRank]].)

Notes:

- If the actor has no relationships, this will return 0.
- If the actor has only negative relationships, this will return the highest. For example, if an actor has two relationship, -1 and -3, this will return -1.

## See Also

- [[getrelationshiprank|GetRelationshipRank]]
- [[getlowestrelationshiprank|GetLowestRelationshipRank]]

## Papyrus Version

[[gethighestrelationshiprank-actor|GetHighestRelationshipRank - Actor]]

