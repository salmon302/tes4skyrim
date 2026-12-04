---
id: playerknows
title: PlayerKnows
source_url: https://ck.uesp.net/wiki/PlayerKnows
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Parameters
  anchor: '#parameters'
- level: 2
  title: Return Value
  anchor: '#return-value'
- level: 2
  title: Bugs
  anchor: '#bugs'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: spell
  text: Spell
- target_id: hasspell
  text: HasSpell
---

Checks to see if the player "knows" the form. This is used for [Magic Effects](/wiki/MagicEffect_Script), [Words of Power](/wiki/WordOfPower_Script), and [Enchantments](/wiki/Enchantment_Script). To check whether the player knows a [[spell|Spell]], use [[hasspell|HasSpell]] instead.

## Parameters

- Knowable Form: The form to check for.

## Return Value

Returns 1 if the Player knows the form.

## Bugs

- While this Condition Function does accept Enchantments as valid forms to check for the Known flag (this was verified by editing a PlayerKnows condition function via xEdit to point at an Enchantment form; it saves correctly and even functions correctly when loaded by the game), the Creation Kit by default is bugged and will not list any enchantments in the list of forms for the PlayerKnows condition function. This bug is fixed by the mod [SSE Creation Kit Fixes](https://www.nexusmods.com/skyrimspecialedition/mods/20061) by Nukem.

## Papyrus Version

- [PlayerKnows - Form](/wiki/PlayerKnows_-_Form)

