---
id: isowner
title: IsOwner
source_url: https://ck.uesp.net/wiki/IsOwner
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links: []
---

**Syntax:**

```
IsOwner NPC/FactionID (optional)
```

**Example:**

```
SpecialObject.IsOwner BrotherhoodSteelFaction
SpecialObject.IsOwner SaraLyonsRef
SpecialObject.IsOwner
```

Returns 1 if calling object is owned by the specified faction/NPC. This only checks actual ownership on the reference not the inherited ownership from the cell. If called without parameter, returns 1 if the calling object is owned by the player (i.e. has no ownership).

## Papyrus Version

[GetActorOwner - ObjectReference](/wiki/GetActorOwner_-_ObjectReference)
[GetFactionOwner - ObjectReference](/wiki/GetFactionOwner_-_ObjectReference)

