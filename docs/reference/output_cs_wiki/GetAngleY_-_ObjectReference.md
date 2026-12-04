---
id: getangley-objectreference
title: GetAngleY - ObjectReference
source_url: https://ck.uesp.net/wiki/GetAngleY_-_ObjectReference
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
- target_id: getanglez-objectreference
  text: GetAngleZ - ObjectReference
- target_id: getheadingangle-objectreference
  text: GetHeadingAngle - ObjectReference
- target_id: getangle
  text: GetAngle
---

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Gets this object's rotation around the y axis.

## Syntax

```
float Function GetAngleY() native
```

## Parameters

None.

## Return Value

This object's rotation around the y axis, in degrees.

## Examples

```
Debug.Trace("We are rotated " + GetAngleY() + " degrees around the Y axis")
```

## Notes

- Actors, including the player, generally cannot rotate about the Y axis, and will therefore almost always return 0.

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [[getanglex-objectreference|GetAngleX - ObjectReference]]
- [[getanglez-objectreference|GetAngleZ - ObjectReference]]
- [[getheadingangle-objectreference|GetHeadingAngle - ObjectReference]]
- [SetAngle - ObjectReference](/wiki/SetAngle_-_ObjectReference)
- [[getangle|GetAngle]] Console Function

