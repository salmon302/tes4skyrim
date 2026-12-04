---
id: getanglex-objectreference
title: GetAngleX - ObjectReference
source_url: https://ck.uesp.net/wiki/GetAngleX_-_ObjectReference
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
- target_id: getangley-objectreference
  text: GetAngleY - ObjectReference
- target_id: getanglez-objectreference
  text: GetAngleZ - ObjectReference
- target_id: getheadingangle-objectreference
  text: GetHeadingAngle - ObjectReference
- target_id: getangle
  text: GetAngle
---

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Gets this object's rotation around the x axis.

## Syntax

```
float Function GetAngleX() native
```

## Parameters

None.

## Return Value

This object's rotation around the x axis, in degrees.

## Examples

```
Debug.Trace("We are rotated " + GetAngleX() + " degrees around the X axis")
```

## Notes

- The X angle for Actors is a value from -90 to 90.
- The X angle for Actors capable of head-tracking generally follows their gaze: below zero is looking up, above zero is looking down.
- The X angle for the Player matches the camera's angle in first person mode, but follows gaze (like NPCs) in third person mode.
- While mounted, the Player's X angle is clamped to a value between -25 and 40, determined by the the camera's Z position.
- While mounted, the Player's mount will have an X angle between -90 and 90, determined by the camera's Z position.

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [[getangley-objectreference|GetAngleY - ObjectReference]]
- [[getanglez-objectreference|GetAngleZ - ObjectReference]]
- [[getheadingangle-objectreference|GetHeadingAngle - ObjectReference]]
- [SetAngle - ObjectReference](/wiki/SetAngle_-_ObjectReference)
- [[getangle|GetAngle]] Console Function

