---
id: getdeadcount-actorbase
title: GetDeadCount - ActorBase
source_url: https://ck.uesp.net/wiki/GetDeadCount_-_ActorBase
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

**Member of:** [ActorBase Script](/wiki/ActorBase_Script)

Obtains the number of actors using this actor base that are dead.

## Syntax

```
int Function GetDeadCount() native
```

## Parameters

None.

## Return Value

The number of actors that use this actor base that are dead.

## Examples

```
; Have we killed 10 archers?
if (ArcherBase.GetDeadCount() >= 10)
  Debug.Trace("10 or more archers are dead")
endIf
```

## See Also

- [ActorBase Script](/wiki/ActorBase_Script)

