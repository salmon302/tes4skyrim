---
id: keyword
title: Keyword
source_url: https://ck.uesp.net/wiki/Keyword
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Keyword Dialog
  anchor: '#keyword-dialog'
outbound_links:
- target_id: location
  text: Locations
- target_id: category-condition-functions
  text: Condition Functions
- target_id: setkeyworddata-location
  text: SetKeywordData
- target_id: getkeyworddata-location
  text: GetKeywordData
- target_id: creationkit-language-policy
  text: 'Language:'
---

A Keyword represents metadata (a named bit of information) that can be added to most objects (such as [[location|Locations]], [Actors](/wiki/Category:Actor), or Named [LinkRefs](/w/index.php?title=LinkRefs&action=edit&redlink=1)). Keywords do nothing in and of themselves, but are often used by [[category-condition-functions|Condition Functions]] or other game systems.

For example:

- Banish spells only affect Actors that have the 'ActorTypeDaedra' Keyword.
- The Enchanting System will prevent the player from disenchanting items with the 'MagicDisallowEnchanting' Keyword.
- The 'VendorItem' Keywords determine which kinds of merchants will buy the item from the player.

## Keyword Dialog

- **ID:** The Keyword's Editor ID.
- **RGB:** Optionally, an RGB color to use for Named LinkRefs that use this Keyword

Optionally, each instance of a Keyword on an object can also be assigned a numeric value. The 'value' of a Keyword can't be set in the Editor, but it can be done through script (see, for example, [[setkeyworddata-location|SetKeywordData]] and [[getkeyworddata-location|GetKeywordData]]).

|  |  |
| --- | --- |
| **[[creationkit-language-policy|Language:]]** | **English**  • [日本語](/wiki/Keyword/ja) |

