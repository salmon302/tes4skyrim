---
id: iscellowner
title: IsCellOwner
source_url: https://ck.uesp.net/wiki/IsCellOwner
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: encounter-zone
  text: Encounter Zone
- target_id: isinmyownedcell
  text: IsInMyOwnedCell
---

**Syntax:**

```
IsCellOwner CellID NPC/FactionID (optional)
```

**Example:**

```
IsCellOwner WhiterunDragonsReach DragonsreachOccupants
IsCellOwner WhiterunBreezehome
```

Returns 1 if the specified cell is owned by the specified NPC or Faction. If the second parameter is left blank, the function returns 1 if the cell is owned by the player.

## Notes

- Most spaces in Skyrim use faction ownership rather than actor ownership.
  - If this condition function is given an actor, and the cell is owned by a faction, then the condition function will always return 0. It doesn't do any further checking e.g. to see if the actor is a member of that faction.
- This condition function checks both ownership data on the cell itself, and ownership data on the cell's [[encounter-zone|Encounter Zone]] (if the cell has one, and if it isn't the hardcoded NoZoneZone).

## See Also

- [[isinmyownedcell|IsInMyOwnedCell]]
- Papyrus: [IsActorOwner - Cell](/wiki/IsActorOwner_-_Cell)
- Papyrus: [IsFactionOwner - Cell](/wiki/IsFactionOwner_-_Cell)

