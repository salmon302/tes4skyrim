---
id: getpositiony-objectreference
title: GetPositionY - ObjectReference
source_url: https://ck.uesp.net/wiki/GetPositionY_-_ObjectReference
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
- target_id: getpositionz-objectreference
  text: GetPositionZ - ObjectReference
---

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Returns the current Y position of the reference.

## Syntax

```
float Function GetPositionY() native
```

## Parameters

None.

## Return Value

The current Y position of the reference.

## Examples

```
Debug.Trace("The box has an y position of: " + box.GetPositionY())
```

## Notes

The object reference's Y property also returns this value.

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [[getpositionx-objectreference|GetPositionX - ObjectReference]]
- [[getpositionz-objectreference|GetPositionZ - ObjectReference]]

