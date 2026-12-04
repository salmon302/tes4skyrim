---
id: isdisabled-objectreference
title: IsDisabled - ObjectReference
source_url: https://ck.uesp.net/wiki/IsDisabled_-_ObjectReference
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

Checks to see if this object is currently disabled.

## Syntax

```
bool Function IsDisabled() native
```

## Parameters

None.

## Return Value

If this object is currently disabled.

## Examples

```
; Is the shield disabled?
if (ShieldProperty.IsDisabled())
  Debug.Trace("The shield is down!")
endIf
```

## Notes

- 'IsDisabled()' is *slightly* faster than [IsEnabled](/wiki/IsEnabled_-_ObjectReference).

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [IsEnabled - ObjectReference](/wiki/IsEnabled_-_ObjectReference)
- [Disable - ObjectReference](/wiki/Disable_-_ObjectReference)
- [Enable - ObjectReference](/wiki/Enable_-_ObjectReference)

