---
id: getflyingstate
title: GetFlyingState
source_url: https://ck.uesp.net/wiki/GetFlyingState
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
- target_id: getisflying
  text: GetIsFlying
- target_id: getflyingstate-actor
  text: GetFlyingState - Actor
---

**Syntax:**

```
[ActorID.]GetFlyingState
```

Returns a value on the current flying state:

```
FLY_STATE_NONE = 0,
FLY_STATE_TAKEOFF = 1,
FLY_STATE_CRUISING = 2,
FLY_STATE_HOVERING = 3,
FLY_STATE_LANDING = 4,
FLY_STATE_SITTING = 5
```

## See Also

- [[getisflying|GetIsFlying]]

## Papyrus Version

[[getflyingstate-actor|GetFlyingState - Actor]]

