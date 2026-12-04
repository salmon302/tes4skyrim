---
id: ismoving
title: IsMoving
source_url: https://ck.uesp.net/wiki/IsMoving
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 3
  title: 'Syntax:'
  anchor: '#syntax'
- level: 3
  title: 'Examples:'
  anchor: '#examples'
outbound_links: []
---

IsMoving returns true if the [Actor](/wiki/Category:Actor) is currently requesting to move. The specific integer value returned depends on the direction of movement:

- 0 - Not moving
- 1 - Forward
- 2 - Backward
- 3 - Left
- 4 - Right

### Syntax:

```
[ActorREF.]IsMoving
```

### Examples:

```
BuddyRef.IsMoving     ;Returns 0 if BuddyRef is not moving, >0 if he is.
```

