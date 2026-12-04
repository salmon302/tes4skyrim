---
id: getrelationshiprank-actor
title: GetRelationshipRank - Actor
source_url: https://ck.uesp.net/wiki/GetRelationshipRank_-_Actor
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
- target_id: getlowestrelationshiprank-actor
  text: GetLowestRelationshipRank - Actor
---

**Member of:** [[actor-script|Actor Script]]

Gets the relationship rank between this actor and another.

**NOTE:** Relationship data is NOT stored for Templated Actors, and any scripts that would set relationship data on a Templated actor will get wiped once your game session is over (which obviously has bad implications for Save/Load).

## Syntax

```
int Function GetRelationshipRank(Actor akOther) native
```

## Parameters

- akOther: The other actor to determine our relationship with.

## Return Value

The relationship rank between the two actors.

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
; Does the daedra like the player?
if daedra.GetRelationshipRank(Game.GetPlayer()) >= 1
  Debug.Trace("Daedra likes the player")
endIf
```

## See Also

- [[actor-script|Actor Script]]
- [[gethighestrelationshiprank-actor|GetHighestRelationshipRank - Actor]]
- [[getlowestrelationshiprank-actor|GetLowestRelationshipRank - Actor]]
- [SetRelationshipRank - Actor](/wiki/SetRelationshipRank_-_Actor)

