---
id: getvatsvalue
title: GetVATSValue
source_url: https://ck.uesp.net/wiki/GetVATSValue
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Parameters
  anchor: '#parameters'
- level: 2
  title: Example
  anchor: '#example'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: spell
  text: Spell
- target_id: actor
  text: Actor
- target_id: getvatsfrontareafree
  text: GetVATSFrontAreaFree
- target_id: getvatsbackareafree
  text: GetVATSBackAreaFree
- target_id: getvatsleftareafree
  text: GetVATSLeftAreaFree
- target_id: getvatsrightareafree
  text: GetVATSRightAreaFree
---

Returns a value from the VATS (kill) camera system. Used to select the best available kill cam at the time of the kill event.

Only used on [Camera Paths](/w/index.php?title=Camera_Paths&action=edit&redlink=1).

## Parameters

**Note:** This condition function is carried over from [Fallout 3](https://en.wikipedia.org/wiki/Fallout_3) and [Fallout: New Vegas](https://en.wikipedia.org/wiki/New_Vegas). As such, many of these parameters are unique to those games and will most likely not return a value under any circumstance in Skyrim. Parameters that are used at least once in Skyrim 1.8.151 and [official plug-ins](http://www.uesp.net/wiki/Skyrim:Official_Plug-ins) are listed in **bold**. Testing will have to be performed to determine if items not listed in **bold** ever return a value.

- **Casting Type Is**
  - **Concentration**
  - Constant Effect
  - **Fire and Forget**
- Cripple Part
- Crit Effect In List
  - *[FormList](/wiki/FormList)*
- Crit Effect Is
  - *[[spell|Spell]]*
- **Delivery Type Is**
  - **Aimed**
  - Contact
  - **Self**
  - Target Actor
  - Target Location
- Dismember Part
- Explode Part
- Is Critical
- Is Fatal
- Is Paralyzing Palm
- Is Stranger
- Is Success
- **Projectile Type Is**
  - Arrow
  - Barrier
  - **Beam**
  - **Cone**
  - **Flame**
  - Lobber
  - Missile
- **Target Distance**
- Target In List
  - *[FormList](/wiki/FormList)*
- Target Is
  - *[[actor|Actor]]*
- Targeted Part
  - BrainCondition
  - EnduranceCondition
  - LeftAttackCondition
  - LeftMobilityCondition
  - PerceptionCondition
  - RightAttackCondition
  - RightMobilityCondition
- **Vats Action**
  - Crouch
  - Heal
  - **Magic Attack**
  - One Hand Melee Attack
  - **Player Death**
  - **Ranged Attack**
  - Reload
  - Stand
  - Switch Weapon
  - Toggle Weapon Drawn
  - Two Hand Melee Attack
  - Unarmed Attack
- Weapon In List
  - *[FormList](/wiki/FormList)*
- Weapon Is
  - *[Weapon](/wiki/Weapon)*
- Weapon Type Is
  - Bow
  - Crossbow
  - HandToHandMelee
  - OneHandAxe
  - OneHandDagger
  - OneHandMace
  - OneHandSword
  - Staff
  - TwoHandAxe
  - TwoHandSword

## Example

The following would return true if the distance to the target were greater than or equal to 256 game units.

[![Chesko confunc GetVATSValue.jpg](/w/images/c/c3/Chesko_confunc_GetVATSValue.jpg)](/wiki/File:Chesko_confunc_GetVATSValue.jpg)

## See Also

- [[getvatsfrontareafree|GetVATSFrontAreaFree]]
- [[getvatsbackareafree|GetVATSBackAreaFree]]
- [[getvatsleftareafree|GetVATSLeftAreaFree]]
- [[getvatsrightareafree|GetVATSRightAreaFree]]

