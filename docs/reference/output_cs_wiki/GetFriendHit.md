---
id: getfriendhit
title: GetFriendHit
source_url: https://ck.uesp.net/wiki/GetFriendHit
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links: []
---

**Syntax:**

```
[ActorID.]GetFriendHit TargetActor
```

**Example:**

```
FriendlyGuard.GetFriendHit player
```

Returns the number friendly hits from the TargetActor. Additionally, this means that if you use "GetFriendHit" as a condition attached to a spell given to a NPC, and set the Subject as the "target," then the spell in this example will trigger when the NPC with the spell is hit by a friendly.

