---
id: getcrimegoldviolent-faction
title: GetCrimeGoldViolent - Faction
source_url: https://ck.uesp.net/wiki/GetCrimeGoldViolent_-_Faction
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
- target_id: getcrimegoldnonviolent-faction
  text: GetCrimeGoldNonViolent - Faction
---

**Member of:** [Faction Script](/wiki/Faction_Script)

Get the amount of crime gold on this faction that the player needs to pay for violent crimes.

## Syntax

```
int Function GetCrimeGoldViolent() native
```

## Parameters

None.

## Return Value

The amount of crime gold on this faction for violent crimes.

## Examples

```
; Get the amount of crime gold owed the police faction for violent crimes
int crimeGold = PoliceFactionProperty.GetCrimeGoldViolent()
```

## See Also

- [Faction Script](/wiki/Faction_Script)
- [[canpaycrimegold-faction|CanPayCrimeGold - Faction]]
- [[getcrimegold-faction|GetCrimeGold - Faction]]
- [[getcrimegoldnonviolent-faction|GetCrimeGoldNonViolent - Faction]]
- [ModCrimeGold - Faction](/wiki/ModCrimeGold_-_Faction)
- [PlayerPayCrimeGold - Faction](/wiki/PlayerPayCrimeGold_-_Faction)
- [SetCrimeGold - Faction](/wiki/SetCrimeGold_-_Faction)
- [SetCrimeGoldViolent - Faction](/wiki/SetCrimeGoldViolent_-_Faction)

