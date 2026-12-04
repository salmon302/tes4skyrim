---
id: getspellusagenum
title: GetSpellUsageNum
source_url: https://ck.uesp.net/wiki/GetSpellUsageNum
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links:
- target_id: actor
  text: Actor
- target_id: spell
  text: Spell
- target_id: magic-effect
  text: magic effects
---

This condition function was introduced in Skyrim; it runs on an [[actor|Actor]] and accepts a [[spell|Spell]] as its argument. Its purpose and return value are not known at this time.

Disassembly indicates that it retrieves one of the [[magic-effect|magic effects]] from the input spell (though we don't know which effect yet). The function then loops over all active effects on the subject reference, and sums the magnitudes of any active effect that uses the same base effect that was retrieved from the spell. The sum of those magnitudes is the function's return value.

