---
id: getopenstate-objectreference
title: GetOpenState - ObjectReference
source_url: https://ck.uesp.net/wiki/GetOpenState_-_ObjectReference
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

Obtains this object's current "open state".

## Syntax

```
int Function GetOpenState() native
```

## Parameters

None

## Return Value

The current "open state" of the object. Will be one of the following:

- 0: None (object can't be opened or closed)
- 1: Open
- 2: Opening
- 3: Closed
- 4: Closing

## Examples

```
; Is this door open or opening?
int openState = JailDoor.GetOpenState()
if (openState == 1 || openState == 2) ; Open or opening
  Debug.Trace("Door is open!")
endIf
```

## Notes

- Will return even on doors with no animations, but doesn't work on AutoLoadDoors (cave entrances).

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [SetOpen - ObjectReference](/wiki/SetOpen_-_ObjectReference)

