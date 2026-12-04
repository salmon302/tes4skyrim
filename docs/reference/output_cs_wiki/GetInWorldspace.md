---
id: getinworldspace
title: GetInWorldspace
source_url: https://ck.uesp.net/wiki/GetInWorldspace
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: getincell
  text: GetInCell
- target_id: getworldspace-objectreference
  text: GetWorldSpace - ObjectReference
---

**Syntax:**

```
[ActorID.]GetInWorldspace WorldspaceName
```

**Example:**

```
GetInWorldspace ChorrolWorld
```

Returns 1 if the actor is currently in one of the exterior cells of the specified worldspace. Always returns 0 if the actor is in an interior cell.

## See Also

- [[getincell|GetInCell]]
- [GetInLocation](/wiki/GetInLocation)

## Papyrus Version

- [[getworldspace-objectreference|GetWorldSpace - ObjectReference]]

