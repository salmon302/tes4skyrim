---
id: isplayerinregion
title: IsPlayerInRegion
source_url: https://ck.uesp.net/wiki/IsPlayerInRegion
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links:
- target_id: region
  text: region
---

This condition takes a [[region|region]] as an argument. It queries the player's parent [cell](/wiki/Cell), and then checks to see whether the list of regions that the cell belongs to contains the argument. If so, the condition returns 1.0; otherwise, it returns 0.0.

Exact region boundaries (e.g. for regions that partially cut through a cell, like border regions) are not checked.

