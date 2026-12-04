---
id: getclass-actorbase
title: GetClass - ActorBase
source_url: https://ck.uesp.net/wiki/GetClass_-_ActorBase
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
- target_id: class
  text: Class
---

**Member of:** [ActorBase Script](/wiki/ActorBase_Script)

Obtains this actor's [Class](/wiki/Class_Script).

## Syntax

```
Class Function GetClass() native
```

## Parameters

None.

## Return Value

The [Class](/wiki/Class_Script) the actor is.

## Examples

```
; Get the class that the player is
ActorBase PlayerBase = Game.GetPlayer().GetBaseObject() as ActorBase
Class PlayerClass = PlayerBase.GetClass()
```

## See Also

- [ActorBase Script](/wiki/ActorBase_Script)
- [SetClass - ActorBase](/wiki/SetClass_-_ActorBase) (SKSE)
- [[class|Class]]

