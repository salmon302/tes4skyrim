---
id: getcrimegoldnonviolent-faction
title: GetCrimeGoldNonViolent - Faction
source_url: https://ck.uesp.net/wiki/GetCrimeGoldNonViolent_-_Faction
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
- target_id: canpaycrimegold-faction
  text: CanPayCrimeGold - Faction
- target_id: getcrimegold-faction
  text: GetCrimeGold - Faction
- target_id: getcrimegoldviolent-faction
  text: GetCrimeGoldViolent - Faction
---

**Member of:** [Faction Script](/wiki/Faction_Script)

Get the amount of crime gold on this faction that the player needs to pay for non-violent crimes.

## Syntax

```
int Function GetCrimeGoldNonViolent() native
```

## Parameters

None.

## Return Value

The amount of crime gold on this faction for non-violent crimes.

## Examples

```
; Get the amount of crime gold owed the police faction for non-violent crimes
int crimeGold = PoliceFactionProperty.GetCrimeGoldNonViolent()
```

## See Also

- [Faction Script](/wiki/Faction_Script)
- [[canpaycrimegold-faction|CanPayCrimeGold - Faction]]
- [[getcrimegold-faction|GetCrimeGold - Faction]]
- [[getcrimegoldviolent-faction|GetCrimeGoldViolent - Faction]]
- [ModCrimeGold - Faction](/wiki/ModCrimeGold_-_Faction)
- [PlayerPayCrimeGold - Faction](/wiki/PlayerPayCrimeGold_-_Faction)
- [SetCrimeGold - Faction](/wiki/SetCrimeGold_-_Faction)
- [SetCrimeGoldViolent - Faction](/wiki/SetCrimeGoldViolent_-_Faction)

