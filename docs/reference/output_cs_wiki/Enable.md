---
id: enable
title: Enable
source_url: https://ck.uesp.net/wiki/Enable
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: disable
  text: Disable
- target_id: getdisabled
  text: GetDisabled
---

Enables the calling object.

- All objects are Enabled by default, which means they are rendered in the game, and if they are [Actors](/wiki/Category:Actor), will process their AI.
- Enable can be used to Enable objects marked 'Starts Disabled', or objects that have been disabled through scripts or console commands.
- Enabled objects are effectively 'turned on':
  - If the player is in their cell, their 3D loads. Any scripts associated with the [OnLoad Event](/wiki/OnLoad_-_ObjectReference) fire.
  - They regain their collision, begin processing Events and AI, and otherwise operate normally.
- The Enable call will fail if the object has an [EnableParent](/w/index.php?title=EnableParent&action=edit&redlink=1). Objects with [EnableParents](/w/index.php?title=EnableParents&action=edit&redlink=1) can never be enabled or disabled through script.
- When called on an Enable Parent, the [FadeIn] property will not be passed to its enable children. They will Enable as through the default Enable (with Fadein=1) was called on them.
  - In order for the Enable Children to Pop In (instead of fade in), you must go to each child and, under the enable parent tab, check the 'Pop In' checkbox.

## Syntax

```
Enable [FadeIn=1]
```

## See Also

[[disable|Disable]]
[[getdisabled|GetDisabled]]

## Papyrus Version

[ObjectReference.Enable (Papyrus)](/wiki/Enable_-_ObjectReference)

