---
id: getshouldattack
title: GetShouldAttack
source_url: https://ck.uesp.net/wiki/GetShouldAttack
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links: []
---

**Syntax:**

```
GetShouldAttack TargetActor
```

**Example:**

```
EvilBanditBoss.GetShouldAttack player
```

Return value indicates the desire of the calling actor to attack the TargetActor. If the return value is greater than 0, the actor will attack the target under normal circumstances (i.e. the actor is aggressive, can detect the target, is not restrained or unconscious, etc.).

