---
id: getsex-actorbase
title: GetSex - ActorBase
source_url: https://ck.uesp.net/wiki/GetSex_-_ActorBase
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
  title: Notes
  anchor: '#notes'
- level: 2
  title: Examples
  anchor: '#examples'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links: []
---

**Member of:** [ActorBase Script](/wiki/ActorBase_Script)

Obtains this actor's sex.

## Syntax

```
int Function GetSex() native
```

## Parameters

None.

## Return Value

The actor's sex, which is one of the following:

- -1: None
- 0: Male
- 1: Female

## Notes

- To check for the sex of a Leveled Actor spawned in the world and not the Leveled Actor's ActorBase in the Editor, call this function on [GetLeveledActorBase - Actor](/wiki/GetLeveledActorBase_-_Actor).

## Examples

```
; Is the player male?
ActorBase PlayerBase = Game.GetPlayer().GetActorBase()
if (PlayerBase.GetSex() == 0)
  Debug.Trace("Player is male")
endIf
```

## See Also

- [ActorBase Script](/wiki/ActorBase_Script)

