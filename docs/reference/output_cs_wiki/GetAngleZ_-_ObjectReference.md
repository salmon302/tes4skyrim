---
id: getanglez-objectreference
title: GetAngleZ - ObjectReference
source_url: https://ck.uesp.net/wiki/GetAngleZ_-_ObjectReference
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
- target_id: getanglex-objectreference
  text: GetAngleX - ObjectReference
- target_id: getangley-objectreference
  text: GetAngleY - ObjectReference
- target_id: getheadingangle-objectreference
  text: GetHeadingAngle - ObjectReference
- target_id: getangle
  text: GetAngle
---

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Gets this object's rotation around the z axis.

## Syntax

```
float Function GetAngleZ() native
```

## Parameters

None.

## Return Value

This object's rotation around the Z axis, in degrees. Z angle is measured with the positive *y*-axis as 0 and increasing clockwise from there.

## Examples

```
Debug.Trace("We are rotated " + GetAngleZ() + " degrees around the Z axis")
```

## Notes

- In the Tamriel worldspace, a Z angle of 0 is North, however, the same is not true of interiors (other exterior worldspaces have not been tested) — GetAngle is based on the game's coordinate system and the Compass is based on the NorthMarker object in each cell. Therefore, GetAngle Z is only useful for determining compass directions in the exterior Tamriel worldspace.
- In addition to the above statement, if the cell doesn't contain a NorthMarker, the Compass will revert back to the coordinate system for that cell.
- Note that standard mathematical notation has 0 starting on the *x*-axis, rather than the *y*-axis, and increases counter-clockwise, not clockwise. Trigonometry (see [Math Script](/wiki/Math_Script)) with the Z angle thus requires using the following conversion formula:

```
float GameAngleZ  ;the game's version
float TrigAngleZ ;the rest of the world's interpretation of the same

GameAngleZ = Game.GetPlayer().GetAngleZ()
if ( GameAngleZ < 90 )
  TrigAngleZ = 90 - GameAngleZ
else
  TrigAngleZ = 450 - GameAngleZ
endif
```

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [[getanglex-objectreference|GetAngleX - ObjectReference]]
- [[getangley-objectreference|GetAngleY - ObjectReference]]
- [[getheadingangle-objectreference|GetHeadingAngle - ObjectReference]]
- [SetAngle - ObjectReference](/wiki/SetAngle_-_ObjectReference)
- [[getangle|GetAngle]] Console Function

