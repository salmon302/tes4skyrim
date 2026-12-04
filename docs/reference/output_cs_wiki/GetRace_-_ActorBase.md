---
id: getrace-actorbase
title: GetRace - ActorBase
source_url: https://ck.uesp.net/wiki/GetRace_-_ActorBase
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

**Member of:** [ActorBase Script](/wiki/ActorBase_Script)

Obtains this actor's [Race](/wiki/Race_Script).

## Syntax

```
Race Function GetRace() native
```

## Parameters

None.

## Return Value

The [Race](/wiki/Race_Script) the actor is.

## Examples

```
; Get the race that the player is
ActorBase PlayerBase = Game.GetPlayer().GetBaseObject() as ActorBase
Race PlayerRace = PlayerBase.GetRace()
```

## Notes

- This will not work for a template NPC or LeveledActor as the actor references (ACHR) are dynamically created.

## See Also

- [ActorBase Script](/wiki/ActorBase_Script)
- [GetLeveledActorBase](/wiki/GetLeveledActorBase_-_Actor)

