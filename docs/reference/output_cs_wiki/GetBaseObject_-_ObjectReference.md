---
id: getbaseobject-objectreference
title: GetBaseObject - ObjectReference
source_url: https://ck.uesp.net/wiki/GetBaseObject_-_ObjectReference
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
- target_id: actor-script
  text: Actor
---

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Obtains the base object for this reference.

## Syntax

```
Form Function GetBaseObject() native
```

## Parameters

None.

## Return Value

The base object for this reference.

## Examples

```
; Obtains the base weapon for this reference
Weapon sword = SwordOfDoomProperty.GetBaseObject() as Weapon
```

## Notes

If this function is called on a leveled [[actor-script|Actor]] it will return the base object shown in the editor (the leveled actor base) and it will NOT return the temporary base object of the actor in the world. To obtain that base object, use [GetLeveledActorBase](/wiki/GetLeveledActorBase_-_Actor) on the actor instead.

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [GetLeveledActorBase - Actor](/wiki/GetLeveledActorBase_-_Actor)

