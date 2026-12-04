---
id: canpaycrimegold-faction
title: CanPayCrimeGold - Faction
source_url: https://ck.uesp.net/wiki/CanPayCrimeGold_-_Faction
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Parameters
  anchor: '#parameters'
- level: 2
  title: Return Value
  anchor: '#return-value'
- level: 2
  title: Examples
  anchor: '#examples'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: getcrimegold-faction
  text: GetCrimeGold - Faction
- target_id: getcrimegoldnonviolent-faction
  text: GetCrimeGoldNonViolent - Faction
- target_id: getcrimegoldviolent-faction
  text: GetCrimeGoldViolent - Faction
---

**Member of:** [Faction Script](/wiki/Faction_Script)

Checks to see if the player can pay the crime gold for this faction.

## Syntax

```
bool Function CanPayCrimeGold() native
```

## Parameters

None.

## Return Value

Whether the player can pay the crime gold or not.

## Examples

```
; Can the player pay the crime gold for the police faction?
bool canPay = PoliceFactionProperty.CanPayCrimeGold()
```

## See Also

- [Faction Script](/wiki/Faction_Script)
- [[getcrimegold-faction|GetCrimeGold - Faction]]
- [[getcrimegoldnonviolent-faction|GetCrimeGoldNonViolent - Faction]]
- [[getcrimegoldviolent-faction|GetCrimeGoldViolent - Faction]]
- [ModCrimeGold - Faction](/wiki/ModCrimeGold_-_Faction)
- [PlayerPayCrimeGold - Faction](/wiki/PlayerPayCrimeGold_-_Faction)
- [SetCrimeGold - Faction](/wiki/SetCrimeGold_-_Faction)
- [SetCrimeGoldViolent - Faction](/wiki/SetCrimeGoldViolent_-_Faction)

