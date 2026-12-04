---
id: getcurrentlocation-objectreference
title: GetCurrentLocation - ObjectReference
source_url: https://ck.uesp.net/wiki/GetCurrentLocation_-_ObjectReference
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
- target_id: geteditorlocation-objectreference
  text: GetEditorLocation - ObjectReference
---

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Obtains this reference's current [Location](/wiki/Location_Script).

## Syntax

```
Location Function GetCurrentLocation() native
```

## Parameters

None.

## Return Value

This reference's current [Location](/wiki/Location_Script).

## Examples

```
; Is this object in the tomb?
if (TombLocationProperty == SwordProperty.GetCurrentLocation())
  Debug.Trace("The sword is in the tomb (but not a child location)!")
endIf
```

## Notes

- If you want to know if the actor is in the location or any of its children, you need to use [IsInLocation](/wiki/IsInLocation_-_ObjectReference).
  - For example, if you want to know if the actor is in SolitudeLocation or any of the city interiors, use IsInLocation(SolitudeLocation).
- If you want to compare two different actors' locations TO one another, you probably want to use [IsSameLocation](/wiki/IsSameLocation_-_Location).
- This function will return NONE until the actor has interacted with a navmesh. Thus, it does not work on a dragon while in flight, or while perched on a building. They must land on the ground first.
- Many wilderness cells don't have a location assigned to them, thus this function will return none.

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [[geteditorlocation-objectreference|GetEditorLocation - ObjectReference]]
- [IsInLocation](/wiki/IsInLocation_-_ObjectReference)
- [IsSameLocation](/wiki/IsSameLocation_-_Location)

