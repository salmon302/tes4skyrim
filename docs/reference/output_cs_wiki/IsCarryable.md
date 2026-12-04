---
id: iscarryable
title: IsCarryable
source_url: https://ck.uesp.net/wiki/IsCarryable
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Example
  anchor: '#example'
outbound_links:
- target_id: constructible-object
  text: Constructible Object
- target_id: idle-animations
  text: Idle Animations
---

This condition function returns 1 if the target object is any of the following form types, or 0 otherwise.

- [Ammo](/wiki/Ammo)
- Apparatus (development leftover from Oblivion)
- [Armor](/wiki/Armor)
- [Book](/wiki/Book)
- [[constructible-object|Constructible Object]]
- [Ingredient](/wiki/Ingredient)
- [Key](/wiki/Key)
- [Leveled Item](/wiki/Leveled_Item)
- [Light](/wiki/Light)
  - The condition *does not* check whether the Light form is flagged as being carryable. All lights are considered carryable.
- [MiscItem](/wiki/MiscItem)
- Note (development leftover from Fallout 3 and New Vegas)
- [Potion](/wiki/Potion)
- [Scroll](/wiki/Scroll)
- [Soul Gem](/wiki/Soul_Gem)
- [Weapon](/wiki/Weapon)

The intended use is for [[idle-animations|Idle Animations]].

## Example

The following would return true if the target object can be picked up.

[![Chesko confunc IsCarryable.jpg](/w/images/2/28/Chesko_confunc_IsCarryable.jpg)](/wiki/File:Chesko_confunc_IsCarryable.jpg)

