---
id: canpaycrimegold
title: CanPayCrimeGold
source_url: https://ck.uesp.net/wiki/CanPayCrimeGold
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
- target_id: getcrimegold
  text: GetCrimeGold
- target_id: modcrimegold
  text: ModCrimeGold
- target_id: setcrimegold
  text: SetCrimeGold
- target_id: canpaycrimegold-faction
  text: CanPayCrimeGold - Faction
---

**Syntax:**

```
ActorRef.CanPayCrimeGold factionID (optional)
```

Returns 1 if the actor has enough gold in inventory to pay his current crime gold, 0 if not. Uses ActorRef's crime faction unless the factionID is specified.

## See Also

[[getcrimegold|GetCrimeGold]]
[[modcrimegold|ModCrimeGold]]
[[setcrimegold|SetCrimeGold]]

## Papyrus Version

[[canpaycrimegold-faction|CanPayCrimeGold - Faction]]

