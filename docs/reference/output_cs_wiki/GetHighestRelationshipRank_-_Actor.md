---
id: gethighestrelationshiprank-actor
title: GetHighestRelationshipRank - Actor
source_url: https://ck.uesp.net/wiki/GetHighestRelationshipRank_-_Actor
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
- level: 2
  title: Notes
  anchor: '#notes'
outbound_links:
- target_id: actor-script
  text: Actor Script
- target_id: getlowestrelationshiprank-actor
  text: GetLowestRelationshipRank - Actor
- target_id: getrelationshiprank-actor
  text: GetRelationshipRank - Actor
---

**Member of:** [Actor Script (Papyrus)](/wiki/Actor_Script_(Papyrus))

Gets the highest relationship rank this actor has.

## Syntax

```
int Function GetHighestRelationshipRank() native
```

## Parameters

None.

## Return Value

The highest relationship rank this actor has.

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
; Get Alice's highest relationship rank
int bestRelationship = Alice.GetHighestRelationshipRank()
```

## See Also

- [[actor-script|Actor Script]]
- [[getlowestrelationshiprank-actor|GetLowestRelationshipRank - Actor]]
- [[getrelationshiprank-actor|GetRelationshipRank - Actor]]
- [SetRelationshipRank - Actor](/wiki/SetRelationshipRank_-_Actor)

## Notes

This function does not take into account changes made during run time. Values from design time show correctly.

```
 actor akRef = Someone
                                                                ; Debug.MessageBox results
 string A = akRef.GetHighestRelationshipRank() + "\n"           ; 0
 string B = PlayerRef.GetHighestRelationshipRank() + "\n"       ; 3
 string C = akRef.GetRelationshipRank(PlayerRef) + "\n"         ; 0
 string D = PlayerRef.GetRelationshipRank(akRef)  + "\n"        ; 0

 akRef.SetRelationshipRank(PlayerRef, 4)
 PlayerRef.SetRelationshipRank(akRef, 4)

 string E = akRef.GetHighestRelationshipRank() + "\n"           ; 0 <- should be 4
 string F = PlayerRef.GetHighestRelationshipRank() + "\n"       ; 3 <- should be 4
 string G = akRef.GetRelationshipRank(PlayerRef) + "\n"         ; 4
 string H = PlayerRef.GetRelationshipRank(akRef)   + "\n"       ; 4

 Debug.MessageBox(A+B+C+D+"*\n"+E+F+G+H)
```

