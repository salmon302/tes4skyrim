---
id: getparentcell-objectreference
title: GetParentCell - ObjectReference
source_url: https://ck.uesp.net/wiki/GetParentCell_-_ObjectReference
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

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Obtains the [Cell](/wiki/Cell_Script) this object is currently in.

## Syntax

```
Cell Function GetParentCell() native
```

## Parameters

None

## Return Value

The [Cell](/wiki/Cell_Script) the object is currently in.

## Examples

```
; Is this object and the player in the same cell?
if (PinkPony.GetParentCell() == Game.GetPlayer().GetParentCell())
  Debug.Trace("We are in the same cell with the pink pony")
endIf
```

## Notes

- If the reference is in an unloaded exterior cell, this function will return None.
- Non-respawning preplaced items can be "destroyed" if you take them, sell them, and wait for the merchant's inventory to reset. [Reportedly](https://afkmods.iguanadons.net/index.php?/topic/3717-skyrim-the-papyrus-function-getparentcell-and-what-may-happen-when-it-runs-on-a-persistent-reference/), when these references are destroyed, their parent cell is reset to their original spawn location.

## See Also

- [Cell Script](/wiki/Cell_Script)
- [ObjectReference Script](/wiki/ObjectReference_Script)

