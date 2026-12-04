---
id: getactorvalue
title: GetActorValue
source_url: https://ck.uesp.net/wiki/GetActorValue
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Notes
  anchor: '#notes'
- level: 3
  title: See Also
  anchor: '#see-also'
- level: 3
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: forceactorvalue
  text: ForceActorValue
- target_id: getbaseactorvalue
  text: GetBaseActorValue
- target_id: modactorvalue
  text: ModActorValue
- target_id: restoreactorvalue
  text: RestoreActorValue
- target_id: setactorvalue
  text: SetActorValue
- target_id: getpermanentactorvalue
  text: GetPermanentActorValue
---

**Syntax:**

```
[ActorID.]GetActorValue StatName
[ActorID.]GetAV StatName
```

**Example:**

```
GetActorValue Strength
```

Returns the current, modified value of the specified stat. GetActorValue can use any stat available to the player or actor (NPCs and creatures).

See [Stats List](/wiki/Stats_List) for a list of stats that can be accessed using GetBaseActorValue.

For Fallout 4, "GetValue" replaces this condition.

## Notes

- As of 1.5 update, the actor value Health no longer works with this condition function.

### See Also

[Stats List](/wiki/Stats_List)
[[forceactorvalue|ForceActorValue]]
[[getbaseactorvalue|GetBaseActorValue]]
[[modactorvalue|ModActorValue]]
[[restoreactorvalue|RestoreActorValue]]
[[setactorvalue|SetActorValue]]
[[getpermanentactorvalue|GetPermanentActorValue]]

### Papyrus Version

[Actor.GetAV (Papyrus)](/wiki/Actor.GetAV_(Papyrus))

