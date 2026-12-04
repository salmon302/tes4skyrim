---
id: geteditorlocation-objectreference
title: GetEditorLocation - ObjectReference
source_url: https://ck.uesp.net/wiki/GetEditorLocation_-_ObjectReference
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
outbound_links:
- target_id: getcurrentlocation-objectreference
  text: GetCurrentLocation - ObjectReference
---

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Obtains this reference's editor [Location](/wiki/Location_Script).

## Syntax

```
Location Function GetEditorLocation() native
```

## Parameters

None.

## Return Value

This reference's editor [Location](/wiki/Location_Script).

## Examples

```
; Did this object start in the tomb?
if (TombLocationProperty == SwordProperty.GetEditorLocation())
  Debug.Trace("The sword started in the tomb!")
endIf
```

## Notes

- Similar to [[getcurrentlocation-objectreference|GetCurrentLocation - ObjectReference]]. If the cell the reference has been placed in, has no location assigned to it, then this function will also return none.

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [[getcurrentlocation-objectreference|GetCurrentLocation - ObjectReference]]

