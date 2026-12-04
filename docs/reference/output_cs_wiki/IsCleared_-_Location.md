---
id: iscleared-location
title: IsCleared - Location
source_url: https://ck.uesp.net/wiki/IsCleared_-_Location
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
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links: []
---

**Member of:** [Location Script](/wiki/Location_Script)

Returns if this location is flagged as cleared or not.

## Syntax

```
bool Function IsCleared() native
```

## Parameters

None.

## Return Value

Whether this location is flagged as cleared or not.

## Examples

```
; Is this location cleared?
if (MyHouseProperty.IsCleared())
  Debug.Trace("My house is cleared")
endIf
```

## Notes

- This function checks if the dungeon is **currently** cleared, as in the moment you clear it, this function will return true. For dungeons that have respawned, this will return false until the boss is killed again, regardless if the dungeon has already been marked as cleared in an earlier run.
- A location is cleared whenever all enemies that have a "Boss" [LocationRefType](/w/index.php?title=LocationRefType&action=edit&redlink=1) assigned to them is killed.

## See Also

- [Location Script](/wiki/Location_Script)

