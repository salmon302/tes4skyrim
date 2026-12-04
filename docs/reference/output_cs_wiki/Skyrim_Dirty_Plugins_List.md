---
id: skyrim-dirty-plugins-list
title: Skyrim Dirty Plugins List
source_url: https://ck.uesp.net/wiki/Skyrim_Dirty_Plugins_List
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 1
  title: Introduction
  anchor: '#introduction'
- level: 1
  title: Quick List of What & What Not to Clean
  anchor: '#quick-list-of-what-what-not-to-clean'
- level: 2
  title: Order For Cleaning Bethesda's Master Files
  anchor: '#order-for-cleaning-bethesda-s-master-files'
- level: 1
  title: Mods Needing Manual Cleaning
  anchor: '#mods-needing-manual-cleaning'
- level: 2
  title: Dawnguard.esm - Manual Cleaning
  anchor: '#dawnguard-esm-manual-cleaning'
- level: 1
  title: Mods You Should NOT Clean
  anchor: '#mods-you-should-not-clean'
- level: 1
  title: Additional TES5Edit Resources
  anchor: '#additional-tes5edit-resources'
outbound_links:
- target_id: tes5edit-cleaning-guide-tes5edit
  text: TES5Edit Cleaning Guide
- target_id: tes5edit-mod-cleaning-tutorial
  text: TES5Edit Mod Cleaning Tutorial
- target_id: fixing-navmesh-deletion-tutorial
  text: Fixing Navmesh Deletion Tutorial
- target_id: tes5edit-scripting-functions
  text: TES5Edit Scripting Functions
- target_id: creationkit-language-policy
  text: 'Language:'
---

# Introduction

Note: Since this is a wiki and anybody can edit it, the original author of this article cannot verify that the information on this page is accurate.

This page is not intended as a store for a list of all dirty plugins, as there are likely thousands, if not tens of thousands, of such plugins. Instead, it should be used to list:

- Cleaning instructions for plugins with wild edits that must be cleaned manually.
- Plugins that should not be cleaned, with reasons given. A plugin may qualify for this list if, for instance, its purpose is to revert changes to weapon stats made by (arbitrary) other plugins so that a script it uses can then implement some combat balancing algorithm correctly. It is anticipated that only a very small number of plugins will qualify for this list.

The lists on this page will not be comprehensive, but built up over time as the cleanliness of plugins available is tested.

# Quick List of What & What Not to Clean

- Do NOT clean Skyrim.esm
- Do NOT clean the unofficial patches (USKP, UDGP, UHFP, UDBP). They have already been cleaned.

## Order For Cleaning Bethesda's Master Files

[![TES5 Apply Filter For Cleaning Update.esm](/w/images/thumb/d/dc/TES5EditCleaningUpdate.jpg/50px-TES5EditCleaningUpdate.jpg)](/wiki/File:TES5EditCleaningUpdate.jpg) [![TES5 Apply Filter For Cleaning Dawnguard.esm](/w/images/thumb/a/af/TES5EditCleaningDawnguard.jpg/50px-TES5EditCleaningDawnguard.jpg)](/wiki/File:TES5EditCleaningDawnguard.jpg) [![TES5 Apply Filter For Cleaning Hearthfires.esm](/w/images/thumb/d/dd/TES5EditCleaningHearthfires.jpg/50px-TES5EditCleaningHearthfires.jpg)](/wiki/File:TES5EditCleaningHearthfires.jpg) [![TES5 Apply Filter For Cleaning Dragonborn.esm](/w/images/thumb/4/4a/TES5EditCleaningDragonborn.jpg/50px-TES5EditCleaningDragonborn.jpg)](/wiki/File:TES5EditCleaningDragonborn.jpg)

:   For Update.esm: Load Skyrim.esm and Update.esm, but only clean Update.esm.
:   For Dawnguard.esm: Load Skyrim.esm, Update.esm, and Dawnguard.esm but only clean Dawnguard.esm.
:   For Hearthfires.esm: Load Skyrim.esm and Hearthfires.esm but only clean Hearthfires.esm.
:   For Dragonborn.esm: Load Skyrim.esm, Update.esm, and Dragonborn.esm but only clean Dragonborn.esm.

# Mods Needing Manual Cleaning

**Cautionary note:** Keep unaltered backup copies of your DLC files somewhere safe in case you need to reinstall them. These are much more difficult to replace from an online source!

## Dawnguard.esm - Manual Cleaning

CELL 00016BCF (Block 5, Sub-Block 3): Remove XEZN subrecord referring to RiftenRatwayZone [ECZN:0009FBB9]. Otherwise it blocks the official fix in Update.esm.

CELL 0001FA4C (Block 2, Sub-Block 1): Wild edit. Remove this record. It's a testing cell.

CELL 00039F67 (Block 5, Sub-Block 1): Wild edit. Remove this record. It's a testing cell.

CELL 0006C3B6 (Block 8, Sub-Block 1): Wild edit. Remove this record. It's a testing cell.

# Mods You Should NOT Clean

There are a very small number of mods out there that contain "dirty edits" intentionally. One reason for this is to sort of do a preemptive strike to combat against truly "dirty" mods that might cause problems. There are other reasons too. The bottom line is do NOT clean the mods below.

[Better Sorting by Headbomb](http://nexusmods.com/skyrim/mods/2730/) or its Compatibility Patches.

[Guard Dialogue Overhaul](http://www.nexusmods.com/skyrim/mods/23390/)

[Convenient Horses](http://www.nexusmods.com/skyrim/mods/14950/)

# Additional TES5Edit Resources

- [TES5Edit](/wiki/TES5Edit)
- [[tes5edit-cleaning-guide-tes5edit|TES5Edit Cleaning Guide]]
- [[tes5edit-mod-cleaning-tutorial|TES5Edit Mod Cleaning Tutorial]]
- [[fixing-navmesh-deletion-tutorial|Fixing Navmesh Deletion Tutorial]]
- [[tes5edit-scripting-functions|TES5Edit Scripting Functions]]
- [Official Elderscrolls TES5Edit forum topic](https://bethesda.net/community/topic/57570/relz-sseedit/)

|  |  |
| --- | --- |
| **[[creationkit-language-policy|Language:]]** | **Enligh**  • [日本語](/wiki/Skyrim_Dirty_Plugins_List/ja) |

