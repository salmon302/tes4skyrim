---
id: ispoison
title: IsPoison
source_url: https://ck.uesp.net/wiki/IsPoison
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links:
- target_id: spell
  text: spell
---

Returns 1 if the ref's base form is a [Potion](/wiki/Potion) with the "is poison" flag set. Returns 0 otherwise.

This function would also return 1 if the ref's base form is any [magic object](/wiki/Category:Magic) whose spell type is "Poison," but outside of potions, that should only be possible if a [[spell|spell]] is being checked via [perk entry points](/wiki/Perk_Entry_Points).

