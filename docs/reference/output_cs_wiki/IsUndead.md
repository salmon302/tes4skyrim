---
id: isundead
title: IsUndead
source_url: https://ck.uesp.net/wiki/IsUndead
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links: []
---

Returns 1 if the actor is a recently animated dead or if they have the ActorTypeUndead [KYWD:00013796] keyword. However, it always returns 0 for the player character and for that reason this function should generally be used together with an ActorTypeUndead keyword check.

