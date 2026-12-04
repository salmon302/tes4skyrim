---
id: getworldspace-objectreference
title: GetWorldSpace - ObjectReference
source_url: https://ck.uesp.net/wiki/GetWorldSpace_-_ObjectReference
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
outbound_links: []
---

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Obtains the [WorldSpace](/wiki/WorldSpace_Script) the object reference is in.

## Syntax

```
WorldSpace Function GetWorldSpace() native
```

## Parameters

None

## Return Value

The [WorldSpace](/wiki/WorldSpace_Script) the reference is currently in.

## Examples

```
; Is our object in the super awesome worldspace?
if myObject.GetWorldSpace() == SuperAwesomeWorldSpace
  Debug.Trace("Object is in position, do something cool!")
endIf
```

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)

