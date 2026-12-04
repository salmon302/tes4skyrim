---
id: getheadingangle-objectreference
title: GetHeadingAngle - ObjectReference
source_url: https://ck.uesp.net/wiki/GetHeadingAngle_-_ObjectReference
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
outbound_links:
- target_id: getanglex-objectreference
  text: GetAngleX - ObjectReference
- target_id: getangley-objectreference
  text: GetAngleY - ObjectReference
- target_id: getanglez-objectreference
  text: GetAngleZ - ObjectReference
---

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Returns the angle between this object's current heading, and the direction from this object toward a target object, in degrees. If you were to add the returned angle to this object's current rotation around the z axis, it would then be facing the target object.

## Syntax

```
float Function GetHeadingAngle(ObjectReference akOther) native
```

## Parameters

- akOther: The target object to measure the angle towards.

## Return Value

The angle in degrees between this object's heading, and the direction of the target object from this one. Clockwise measures are positive, counterclockwise measures are negative.

## Examples

```
;Assume a view from above:
;
;              C
;              |
;              |
;              |
;            , A------->  (A's heading [A is facing this direction])
;        , '    `
;    , '          `
;  D                `
;                     `
;                       `
;                         B

float fAngle = A.GetHeadingAngle(B) ;fAngle will equal 45.0
float gAngle = A.GetHeadingAngle(C) ;gAngle will equal -90.0
float hAngle = A.GetHeadingAngle(D) ;hAngle will equal 150.0 (approx)
```

```
; Have the statue face the player
float zOffset = Statue.GetHeadingAngle(Game.GetPlayer())
Statue.SetAngle(Statue.GetAngleX(), Statue.GetAngleY(), Statue.GetAngleZ() + zOffset)
```

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [[getanglex-objectreference|GetAngleX - ObjectReference]]
- [[getangley-objectreference|GetAngleY - ObjectReference]]
- [[getanglez-objectreference|GetAngleZ - ObjectReference]]
- [SetAngle - ObjectReference](/wiki/SetAngle_-_ObjectReference)

