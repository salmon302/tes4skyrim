---
id: getdead
title: GetDead
source_url: https://ck.uesp.net/wiki/GetDead
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: killactor
  text: KillActor
- target_id: getdeadcount
  text: GetDeadCount
- target_id: isdead-actor
  text: IsDead - Actor
---

**Syntax:**

```
 [ActorID.]GetDead
```

**Example:**

```
 BossGoblin.GetDead
```

Returns 1 if the object reference is dead.

## Notes

- This is more accurate than checking the actor's health because there are circumstances when the actor can die without losing all of their health (such as through [[killactor|KillActor]]).
- It will also return a correct result for a respawning reference (ie a guard) returning 1 if the reference is currently dead, and 0 when the reference respawns later.

## See Also

- [[getdeadcount|GetDeadCount]]

## Papyrus Version

[[isdead-actor|IsDead - Actor]]

