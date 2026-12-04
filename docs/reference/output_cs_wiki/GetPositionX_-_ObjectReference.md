---
id: getpositionx-objectreference
title: GetPositionX - ObjectReference
source_url: https://ck.uesp.net/wiki/GetPositionX_-_ObjectReference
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
- target_id: getpositiony-objectreference
  text: GetPositionY - ObjectReference
- target_id: getpositionz-objectreference
  text: GetPositionZ - ObjectReference
---

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Returns the current X position of the reference.

## Syntax

```
float Function GetPositionX() native
```

## Parameters

None.

## Return Value

The current X position of the reference.

## Examples

```
Debug.Trace("The box has an x position of: " + box.GetPositionX())
```

```
; using the hardcoded property as a shortcut to this function
Debug.Trace("The box has an x position of: " + box.X)
```

## Notes

The object reference's X property also returns this value.

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [[getpositiony-objectreference|GetPositionY - ObjectReference]]
- [[getpositionz-objectreference|GetPositionZ - ObjectReference]]

