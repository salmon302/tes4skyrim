---
id: setcrimegold
title: SetCrimeGold
source_url: https://ck.uesp.net/wiki/SetCrimeGold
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
---

**Syntax:**

```
Actor.SetCrimeGold Int CrimeFactionID (optional)
```

Sets the player's current crime gold to the specified amount for the specified crime faction. Does not add any specific crime done by the Actor.

**Example:**

```
Player.SetCrimeGold 100 000267EA
```

This example sets the player's current crime gold to 100 in CrimeFactionWhiterun.

## See Also

[[getcrimegold|GetCrimeGold]]
[[modcrimegold|ModCrimeGold]]

## Papyrus Version

[SetCrimeGold - Faction](/wiki/SetCrimeGold_-_Faction)

