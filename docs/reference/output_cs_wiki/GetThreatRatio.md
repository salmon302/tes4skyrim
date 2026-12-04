---
id: getthreatratio
title: GetThreatRatio
source_url: https://ck.uesp.net/wiki/GetThreatRatio
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Description
  anchor: '#description'
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Examples
  anchor: '#examples'
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links: []
---

## Description

GetThreatRatio returns the calculated threat ratio between two specified actors.

A single actor's threat level is calculated using the formula below. The threat ratio between two actors is one actor's threat level divided by the other actor's threat level.

**Failed to parse (SVG (MathML can be enabled via browser plugin): Invalid response ("Math extension cannot connect to Restbase.") from server "https://wikimedia.org/api/rest\_v1/":): {\displaystyle Threat\ Level = Estimated\ DPS \times \dfrac{Current\ Health\ AV}{1 - \operatorname{min}\left(\dfrac{fArmorScalingFactor \times Damage\ Resist\ AV}{100} , 0.99\right)} }**

For the threat level calculation, the armor's estimated defense and estimated offense are multiplied together. The estimated defense is their current health, divided by the inverse of their armor protection (their Damage Resistance [actor value](/wiki/Actor_value) scaled by the *fArmorScalingFactor* [game setting](/wiki/Game_Settings)), with the divisor clamped to avoid a division by zero. The estimated offense is the actor's estimated DPS (damage per second) given their currently equipped [weapon](/wiki/Weapon) (defaulting to the Unarmed weapon) and [ammo](/wiki/Ammo).

## Syntax

```
ActorRef.GetThreatRatio ActorRef
```

## Examples

```
ActorRef.GetThreatRatio Player
```

Function returns the threat ratio between ActorRef and the Player.

## Notes

- Threat ratio is higher when the player is "stronger" than nearby enemies. The game uses this to determine when combat music should be played (if the enemies are strong enough compared to the player to drop the threat ratio below fCombatMusicPlayerTargetedThreatRatio).

## See Also

