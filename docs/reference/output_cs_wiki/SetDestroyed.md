---
id: setdestroyed
title: SetDestroyed
source_url: https://ck.uesp.net/wiki/SetDestroyed
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: disable
  text: Disabled
---

SetDestroyed flags the calling object as 'Destroyed'. Objects that have been Destroyed no longer present mouseover text and cannot be activated.

Note that they still exist, and continue to render and process events normally - they are *not* [[disable|Disabled]] or [Deleted](/w/index.php?title=Delete&action=edit&redlink=1), and their visual [Destruction State](/w/index.php?title=Destruction_State&action=edit&redlink=1), if any, is unaffected.

## Syntax

```
SetDestroyed 1 ;Sets the Destroyed Flag. Object is destroyed.
SetDestroyed 0 ;Clears the Destroyed Flag. Object is no longer destroyed and resumes normal operation.
```

## Papyrus Version

[ObjectReference.SetDestroyed (Papyrus)](/wiki/SetDestroyed_-_ObjectReference)

