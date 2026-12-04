---
id: getlowestrelationshiprank
title: GetLowestRelationshipRank
source_url: https://ck.uesp.net/wiki/GetLowestRelationshipRank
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
- target_id: gethighestrelationshiprank
  text: GetHighestRelationshipRank
- target_id: getlowestrelationshiprank-actor
  text: GetLowestRelationshipRank - Actor
---

**Syntax:**

```
[ActorID.]GetLowestRelationshipRank
```

**Example:**

```
GetLowestRelationshipRank
```

Returns the actor's lowest defined relationship rank. (For list of ranks see [[getrelationshiprank|GetRelationshipRank]].)

Notes:

- If the actor has no relationships, this will return 0.
- If the actor has only positive relationships, this will return the lowest. For example, if an actor has two relationship, 1 and 3, this will return 1.

## See Also

- [[getrelationshiprank|GetRelationshipRank]]
- [[gethighestrelationshiprank|GetHighestRelationshipRank]]

## Papyrus Version

[[getlowestrelationshiprank-actor|GetLowestRelationshipRank - Actor]]

