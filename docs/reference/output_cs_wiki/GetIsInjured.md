---
id: getisinjured
title: GetIsInjured
source_url: https://ck.uesp.net/wiki/GetIsInjured
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links:
- target_id: race
  text: Race
---

Checks the *Injured* boolean variable in the subject actor's animation graph. If the variable is true, this condition returns 1.0. Otherwise, it returns zero.

The *Injured* variable is automatically set to true when an actor's health, as a percentage, falls below its [[race|Race]]'s Injured Health Percentage. (There are other requirements involved that have not yet been decoded; interested reverse-engineers for Skyrim Classic should look near 0x006DFD5F).

