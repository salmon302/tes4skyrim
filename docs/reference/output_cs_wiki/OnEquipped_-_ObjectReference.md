---
id: onequipped-objectreference
title: OnEquipped - ObjectReference
source_url: https://ck.uesp.net/wiki/OnEquipped_-_ObjectReference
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

Event called when the object reference has been equipped by an actor.

## Syntax

```
Event OnEquipped(Actor akActor)
```

## Parameters

- akActor: The actor that equipped this object.

## Examples

```
Event OnEquipped(Actor akActor)
  if akActor == Game.GetPlayer()
    Debug.Trace("We were equipped by the player!")
  endIf
endEvent
```

## Notes

- When an object is equipped it is inside a container, which means that you cannot call Member Functions on it. (Unless it is a persistent reference)
- This event wont always fire. If the item is being equipped normally through the Inventory it works as intended. If it equipped through the console or papyrus calls instead, the event will not fire.

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [OnUnequipped - ObjectReference](/wiki/OnUnequipped_-_ObjectReference)
- [OnObjectEquipped - Actor](/wiki/OnObjectEquipped_-_Actor)
- [OnObjectUnequipped - Actor](/wiki/OnObjectUnequipped_-_Actor)

