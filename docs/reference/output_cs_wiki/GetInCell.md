---
id: getincell
title: GetInCell
source_url: https://ck.uesp.net/wiki/GetInCell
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
- target_id: getincurrentloc
  text: GetInCurrentLoc
- target_id: getincurrentlocalias
  text: GetInCurrentLocAlias
- target_id: getinsamecell
  text: GetInSameCell
- target_id: getinworldspace
  text: GetInWorldspace
- target_id: getparentcell-objectreference
  text: GetParentCell - ObjectReference
---

**Syntax:**

```
 [ActorID.]GetInCell CellName
```

**Example:**

```
 GetInCell Chorrol
```

Returns true if the actor's current cell is the specified cell.

**Note:** In previous Elder Scrolls games, this condition matched the beginning of the name. Checking `GetInCell Chorrol` would match "Chorrol", "Chorrol01", "ChorrolFarm", etc. Skyrim's version of this function **DOES NOT** work this way. The cell must be an *exact* match. This mechanism has been replaced with the location hierarchy and the [[getincurrentloc|GetInCurrentLoc]] and [[getincurrentlocalias|GetInCurrentLocAlias]] condition functions.

## See Also

- [[getinsamecell|GetInSameCell]]
- [[getinworldspace|GetInWorldspace]]
- [GetInLocation](/wiki/GetInLocation)

## Papyrus Version

[[getparentcell-objectreference|GetParentCell - ObjectReference]]

