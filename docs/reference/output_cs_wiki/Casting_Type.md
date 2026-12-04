---
id: casting-type
title: Casting Type
source_url: https://ck.uesp.net/wiki/Casting_Type
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links:
- target_id: spell
  text: Spells
- target_id: creationkit-language-policy
  text: 'Language:'
---

All [[spell|Spells]], [Enchantments](/wiki/Enchantment), [Potions](/wiki/Potion), and [Scrolls](/wiki/Scroll) have a Casting Type, which must match the Casting Type of the [Magic Effects](/wiki/Magic_Effects) in their Effects list. The casting types are defined as follows:

- Constant Effect [0] - These spells are always active (like Racial Abilities), or start and end based on a specific action (like equipping enchanted armor).
- Fire and Forget [1] - These spells are cast once, and end when their duration expires or the target somehow dispels the spell.
  - 'Instant' effects, such as most Powers and Potions, use the Fire and Forget Casting Type.
- Concentration [2] - The caster of the spell must maintain the spell. The spell starts when the actor casts it, and ends when the caster deliberately stops casting it, runs out of magicka, or is otherwise interrupted.

|  |  |
| --- | --- |
| **[[creationkit-language-policy|Language:]]** | **English**  • [日本語](/wiki/Casting_Type/ja) |

