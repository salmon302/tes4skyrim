---
id: encounter-zone
title: Encounter Zone
source_url: https://ck.uesp.net/wiki/Encounter_Zone
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 1
  title: Encounter Zone Object
  anchor: '#encounter-zone-object'
- level: 1
  title: Encounter Zone Dialog
  anchor: '#encounter-zone-dialog'
- level: 2
  title: ID
  anchor: '#id'
- level: 2
  title: Min Level
  anchor: '#min-level'
- level: 2
  title: Max Level
  anchor: '#max-level'
- level: 2
  title: Match PC Below Minimum Level
  anchor: '#match-pc-below-minimum-level'
- level: 2
  title: Never Resets
  anchor: '#never-resets'
- level: 2
  title: Disable Combat Boundary
  anchor: '#disable-combat-boundary'
- level: 2
  title: Location
  anchor: '#location'
- level: 2
  title: Analyze Loot
  anchor: '#analyze-loot'
- level: 2
  title: Ownership
  anchor: '#ownership'
- level: 3
  title: NPC
  anchor: '#npc'
- level: 3
  title: Faction
  anchor: '#faction'
- level: 3
  title: Required Rank
  anchor: '#required-rank'
- level: 1
  title: Examples
  anchor: '#examples'
- level: 3
  title: BoulderfallCaveZone
  anchor: '#boulderfallcavezone'
- level: 3
  title: BleakFallsBarrowZone
  anchor: '#bleakfallsbarrowzone'
- level: 3
  title: ValthumeZone
  anchor: '#valthumezone'
outbound_links:
- target_id: object-window
  text: Object Window
- target_id: world-spaces
  text: World Spaces
- target_id: reference
  text: References
- target_id: cell-reset
  text: reset
- target_id: location
  text: Location
---

# Encounter Zone Object

**Encounter Zone** objects are found in the [[object-window|Object Window]] under [WorldData](/wiki/Category:WorldData). [Interior Data](/wiki/Interior_Data) of interior cells, [[world-spaces|World Spaces]], and individual [[reference|References]] can be tagged with an Encounter Zone. In short, an Encounter Zone dictates how Leveled Lists are generated.

To create a new Encounter Zone, right-click in the list of encounter zones in the [[object-window|Object Window]] and select "new" from the popup. To create a new encounter zone based off an existing encounter zone, right-click the encounter zone you wish to use as a basis and select "duplicate". To delete an existing encounter zone, right-click that encounter zone and select delete.

# Encounter Zone Dialog

To open an Encounter Zone object, double-click an existing Encounter Zone or right-click on one and select "new".

## ID

Editor ID for the Encounter Zone.

## Min Level

The minimum level (integer, default 0) the encounter zone can be calculated. In other words, if the player's level is less than the minimum level, the encounter zone will ignore the player's level and use the minimum level.

## Max Level

The maximum level (integer, default 0) the encounter zone can be calculated. If left 0 (zero), the encounter zone will not max out.

## Match PC Below Minimum Level

If checked, the encounter zone will match the player's level if the player enters the encounter zone below the minimum level.

## Never Resets

The encounter zone will never [[cell-reset|reset]], no matter how much time passes. The encounter zone will maintain its current state forever.

## Disable Combat Boundary

Actors in combat with the player only follow the player through load doors that lead to the same encounter zone. With this box checked, actors in combat with the player will ignore this rule and follow the player into a different encounter zone.

## Location

The [[location|Location]] used by the Encounter Zone.

## Analyze Loot

This generates a sample list of loot the player can acquire from the zone, including that found on containers, NPCs, creatures, or loose in the world. (Not generally used and only generates samples up to level 25.)

## Ownership

### NPC

Can choose an NPC that owns everything in the cell.

### Faction

Can choose a faction that owns everything in the cell.

### Required Rank

The rank required in order to own everything in the cell.

# Examples

Three examples of encounter zones are shown below.

### BoulderfallCaveZone

This area has a minimum level of 6 and no maximum level, and [[cell-reset|resets]] normally. If the player enters this zone below level 6, the encounter zone will ignore the player's level and calculate using its minimum level of 6.

### BleakFallsBarrowZone

This area has a minimum level of 6, a maximum level of 20, and [[cell-reset|resets]] normally. This means that if the player enters the zone below level 6, the encounter zone will ignore the player's level and calculate using its minimum level of 6. If the player enters the zone above level 20, the encounter zone will calculate at level 20, and no higher.

### ValthumeZone

This area has a minimum level of 24 and no maximum level, and never resets. This means that if the player enters the encounter zone below level 24, the encounter zone will ignore the player's level and calculate using its minimum level of 24. Keep in mind that the higher the minimum level of the encounter zone, the more difficult the zone will be for players well below the min level. In the ValthumeZone example, a level 2 player will find this zone extremely difficult because the zone will ignore the player's level and calculate as if the player is level 24.

- [![BoulderfallCaveZone](/w/images/thumb/4/47/Jb_EncounterZone01a.jpg/88px-Jb_EncounterZone01a.jpg)](/wiki/File:Jb_EncounterZone01a.jpg)

  BoulderfallCaveZone
- [![BleakFallsBarrowZone](/w/images/thumb/e/e4/Jb_EncounterZone01b.jpg/88px-Jb_EncounterZone01b.jpg)](/wiki/File:Jb_EncounterZone01b.jpg)

  BleakFallsBarrowZone
- [![ValthumeZone](/w/images/thumb/3/3b/Jb_EncounterZone01c.jpg/88px-Jb_EncounterZone01c.jpg)](/wiki/File:Jb_EncounterZone01c.jpg)

  ValthumeZone

