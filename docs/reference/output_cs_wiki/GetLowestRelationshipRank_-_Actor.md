---
id: getlowestrelationshiprank-actor
title: GetLowestRelationshipRank - Actor
source_url: https://ck.uesp.net/wiki/GetLowestRelationshipRank_-_Actor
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
- target_id: gethighestrelationshiprank-actor
  text: GetHighestRelationshipRank - Actor
- target_id: getrelationshiprank-actor
  text: GetRelationshipRank - Actor
---

**Member of:** [[actor-script|Actor Script]]

Gets the lowest relationship rank this actor has.

## Syntax

```
int Function GetLowestRelationshipRank() native
```

## Parameters

None.

## Return Value

The lowest relationship rank this actor has.

The following values are returned:

- 4: Lover
- 3: Ally
- 2: Confidant
- 1: Friend
- 0: Acquaintance
- -1: Rival
- -2: Foe
- -3: Enemy
- -4: Archnemesis

## Examples

```
; Get Alice's lowest relationship rank
int worstRelationship = Alice.GetLowestRelationshipRank()
```

## See Also

- [[actor-script|Actor Script]]
- [[gethighestrelationshiprank-actor|GetHighestRelationshipRank - Actor]]
- [[getrelationshiprank-actor|GetRelationshipRank - Actor]]
- [SetRelationshipRank - Actor](/wiki/SetRelationshipRank_-_Actor)

