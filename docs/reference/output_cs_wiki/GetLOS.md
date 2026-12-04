---
id: getlos
title: GetLOS
source_url: https://ck.uesp.net/wiki/GetLOS
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: haslos-actor
  text: HasLOS - Actor
---

**Syntax:**

```
[ActorID.]GetLOS ObjectID
```

**Example:**

```
testActor.GetLOS TestMarker
```

Returns true if calling actor has line of sight to the specified object. Can only be called on actors.

## Notes

- When called on a non-player actor, the supplied ObjectID must be another actor or getLOS will return false, even when the object is within line of sight.
- When called on the player...
  - ...non-actors can be specified as an objectID.
    - If the objectID parameter is not an actor, however, this function is quite slow and should not be run every frame.
  - ...it returns true if the *camera* can see the object, **not** if the player-character can see the object. This means that in Third-Person, GetLOS may return true for objects *behind* the player, if they are close enough that they can be seen with the camera.
- When called on a disabled actor, it crashes the game

## Papyrus Version

[[haslos-actor|HasLOS - Actor]]

