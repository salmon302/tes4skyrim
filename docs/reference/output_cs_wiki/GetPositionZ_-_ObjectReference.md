---
id: getpositionz-objectreference
title: GetPositionZ - ObjectReference
source_url: https://ck.uesp.net/wiki/GetPositionZ_-_ObjectReference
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
- target_id: getpositionx-objectreference
  text: GetPositionX - ObjectReference
- target_id: getpositiony-objectreference
  text: GetPositionY - ObjectReference
---

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Returns the current Z position of the reference.

## Syntax

```
float Function GetPositionZ() native
```

## Parameters

None.

## Return Value

The current Z position of the reference.

## Examples

```
Debug.Trace("The box has an z position of: " + box.GetPositionZ())
```

## Notes

- The object reference's Z property also returns this value.
- The Z position is usually a negative number.
- The higher you are in the game (i.e. on a mountain, hill, ...), the more positive the value of the Z position will be. The lower you are, the more negative the value of the Z position will be.

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [[getpositionx-objectreference|GetPositionX - ObjectReference]]
- [[getpositiony-objectreference|GetPositionY - ObjectReference]]

