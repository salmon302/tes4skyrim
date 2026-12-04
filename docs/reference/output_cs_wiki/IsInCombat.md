---
id: isincombat
title: IsInCombat
source_url: https://ck.uesp.net/wiki/IsInCombat
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: isignoringcombat
  text: ignoring combat
---

Returns 1 if the actor is currently in combat, or 0 otherwise.

This condition takes a single integer argument (optional, its value defaulting to 0, when calling the function via the console). If the integer is non-zero, and the actor is in combat but is also [[isignoringcombat|ignoring combat]], then this function will return 0.

## Papyrus Version

[IsInCombat - Actor](/wiki/IsInCombat_-_Actor)

