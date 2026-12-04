---
id: getbaseactorvalue
title: GetBaseActorValue
source_url: https://ck.uesp.net/wiki/GetBaseActorValue
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
- level: 3
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: getactorvalue
  text: GetActorValue
- target_id: getbaseactorvalue-actor
  text: GetBaseActorValue - Actor
- target_id: forceactorvalue
  text: ForceActorValue
- target_id: getactorvalueinfo
  text: GetActorValueInfo
- target_id: modactorvalue
  text: ModActorValue
- target_id: restoreactorvalue
  text: RestoreActorValue
- target_id: setactorvalue
  text: SetActorValue
---

**Syntax:**

```
[ActorID.]GetBaseActorValue StatName
[ActorID.]GetBaseAV StatName
```

**Example:**

```
GetBaseActorValue Health
```

Returns the base value of the specified stat. To see the current, modified value, use [[getactorvalue|GetActorValue]].

See [Stats List](/wiki/Stats_List) for a list of stats that can be accessed using GetBaseActorValue.

## Papyrus Version

[[getbaseactorvalue-actor|GetBaseActorValue - Actor]]

### See Also

[Stats List](/wiki/Stats_List)
[[forceactorvalue|ForceActorValue]]
[[getactorvalue|GetActorValue]]
[[getactorvalueinfo|GetActorValueInfo]]
[[modactorvalue|ModActorValue]]
[[restoreactorvalue|RestoreActorValue]]
[[setactorvalue|SetActorValue]]

