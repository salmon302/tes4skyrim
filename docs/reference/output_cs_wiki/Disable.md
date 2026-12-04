---
id: disable
title: Disable
source_url: https://ck.uesp.net/wiki/Disable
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
- target_id: enable
  text: Enabled
- target_id: getdisabled
  text: GetDisabled
---

Disables the calling object.

- Disabled objects are effectively 'turned off':
  - If loaded, their 3D unloads.
    - Any scripts associated with the [Unload Event](/wiki/OnUnload_-_ObjectReference) fire.
    - They will not load again until they have been [[enable|Enabled]].
  - Disabled objects have no collision.
  - Disabled objects do not process most events (like [OnTriggerEnter](/wiki/OnTriggerEnter_-_ObjectReference)). They otherwise run scripts as usual.
  - Disabled objects cannot be forced to activate objects via a scripted [Activate](/wiki/Activate_-_ObjectReference) function.
  - Disabled [Actors](/wiki/Category:Actor) do not process their AI.
- Disabled objects have *not* been [Deleted](/wiki/Delete_-_ObjectReference). They are not removed from the game, they just don't render. Do not rely on Disable to prevent savegame bloat by removing objects.
- The Disable call will fail if the object has an [EnableParent](/w/index.php?title=EnableParent&action=edit&redlink=1). Objects with [EnableParents](/w/index.php?title=EnableParents&action=edit&redlink=1) can never be enabled or disabled through script.
- The "FadeIn" parameter does not affect the Enable Children of a parent. The Enable Children will still pop out when disabled.
  - So, in order to have all of the references fade out instead of pop you will need to call "Disable 1" on all of them individually.
- Disabling the object on which a spell is active during the [ScriptEffectStart](/w/index.php?title=ScriptEffectStart&action=edit&redlink=1) block causes unpredictable behavior in the later spell blocks.
  - [ScriptEffectUpdate](/w/index.php?title=ScriptEffectUpdate&action=edit&redlink=1) blocks will execute several times, but not for the full duration of the spell.
  - The [ScriptEffectFinish](/w/index.php?title=ScriptEffectFinish&action=edit&redlink=1) block will sometimes fail to execute.

## Syntax

```
Disable [FadeIn=0]
```

## See Also

[[enable|Enable]]
[[getdisabled|GetDisabled]]

## Papyrus Version

[ObjectReference.Disable (Papyrus)](/wiki/Disable_-_ObjectReference)

