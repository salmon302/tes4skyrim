---
id: getrelationshiprank
title: GetRelationshipRank
source_url: https://ck.uesp.net/wiki/GetRelationshipRank
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Relationship Ranks
  anchor: '#relationship-ranks'
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 3
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: setrelationshiprank
  text: SetRelationshipRank
---

**Syntax:**

```
[ActorID.]GetRelationshipRank ActorID
```

**Example:**

```
GetRelationshipRank player
```

Returns the actor's relationship rank with the player.

## Relationship Ranks

```
 4	Lover
 3	Ally
 2	Confidant
 1	Friend
 0	Acquaintance
-1	Rival
-2	Foe
-3	Enemy
-4	Archnemesis
```

## See Also

- [[setrelationshiprank|SetRelationshipRank]]
- [ModRegard](/w/index.php?title=ModRegard&action=edit&redlink=1)

### Papyrus Version

[Actor.GetRelationshipRank (Papyrus)](/wiki/Actor.GetRelationshipRank_(Papyrus))

