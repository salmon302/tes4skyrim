---
id: constructible-object
title: Constructible Object
source_url: https://ck.uesp.net/wiki/Constructible_Object
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Constructible Object Dialog
  anchor: '#constructible-object-dialog'
outbound_links: []
---

Constructible Objects define the materials needed for a crafting recipe, the item created by that recipe, and the conditions that determine whether or not the player is able to craft the item.

Constructible objects are used for both recipes that create new items, and recipes that improve existing items. The difference lies purely in the workbench keyword: different workbenches open different menus, and the menus will in turn handle the recipes differently. To create a recipe for improving an existing item, you must set the existing item as the Created Object, and assign a Workbench Keyword that is only used by crafting stations that improve items (e.g. grindstones).

## Constructible Object Dialog

- **ID:** Editor ID of the recipe
- **Created Object:** What the recipe produces
- **Created Object Count:** How many objects are created per crafting
- **Workbench Keyword:** The crafting furniture where the object is created
- **Required Item List:**
  - **Object:** Object needed for the recipe
  - **Count:** How many of the object are needed for the recipe
- **Match Conditions:** Pre-requisites for the recipe to appear in the crafting menu

[![ConstructibleObjectWindow.png](/w/images/4/47/ConstructibleObjectWindow.png)](/wiki/File:ConstructibleObjectWindow.png)

