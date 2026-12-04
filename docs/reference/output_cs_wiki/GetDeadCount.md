---
id: getdeadcount
title: GetDeadCount
source_url: https://ck.uesp.net/wiki/GetDeadCount
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: getdead
  text: GetDead
- target_id: getdeadcount-actorbase
  text: GetDeadCount - ActorBase
---

**Syntax:**

```
 GetDeadCount ActorBaseID
```

**Example:**

```
 GetDeadCount Goblin
```

Returns the total number of this creature/NPC type that have been killed. Note that the parameter is an actor base ID, so you cannot use this function to test whether a named object reference has been killed.

## See Also

[[getdead|GetDead]]

## Papyrus Version

[[getdeadcount-actorbase|GetDeadCount - ActorBase]]

