---
id: getcurrentdestructionstage-objectreference
title: GetCurrentDestructionStage - ObjectReference
source_url: https://ck.uesp.net/wiki/GetCurrentDestructionStage_-_ObjectReference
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

Obtains the current destruction stage of the object.

## Syntax

```
int Function GetCurrentDestructionStage() native
```

## Parameters

None.

## Return Value

The object's current destruction stage.

## Examples

```
; Has megaton hit stage 2 destruction yet?
if (MegatonReference.GetCurrentDestructionStage() >= 2)
  Debug.Trace("Wow, you've really beat that town up!")
endIf
```

## Notes

A completely undamaged object appears to have a destruction stage of -1.

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [ClearDestruction - ObjectReference](/wiki/ClearDestruction_-_ObjectReference)
- [DamageObject - ObjectReference](/wiki/DamageObject_-_ObjectReference)
- [OnDestructionStageChanged - ObjectReference](/wiki/OnDestructionStageChanged_-_ObjectReference)

