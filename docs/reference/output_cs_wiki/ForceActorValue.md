---
id: forceactorvalue
title: ForceActorValue
source_url: https://ck.uesp.net/wiki/ForceActorValue
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
- level: 3
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: modactorvalue
  text: ModActorValue
- target_id: getactorvalue
  text: GetActorValue
- target_id: getactorvalueinfo
  text: GetActorValueInfo
- target_id: getbaseactorvalue
  text: GetBaseActorValue
- target_id: restoreactorvalue
  text: RestoreActorValue
- target_id: setactorvalue
  text: SetActorValue
---

**Syntax:**

```
[ActorID.]ForceActorValue StatName value
[ActorID.]ForceAV StatName value
```

**Example:**

```
ForceActorValue Health 50
```

ForceActorValue modifies the current stat to the specified value (not to be confused with SetActorValue, which changes the BASE value of the stat). The equivalent of:

```
Short modParameter
Set modParameter to ( 50 - GetActorValue Health )
ModActorValue Health, modParameter
```

Because the GetActorValue function returns the current state, including all effects, damage, and other ModActorValue numbers, ForceActorValue will produce different ModActorValue results at different times.

Note that like ModActorValue, when used in a script this change is permanent. See [[modactorvalue|ModActorValue]] for discussion of how this works.

## Notes

- Should never be used on the player, as it will seriously screw up that actor value when combined with other mods or scripts that adjust it or depend on it.

See [Stats List](/wiki/Stats_List) for a list of stats that can be accessed using GetBaseActorValue.

## Papyrus Version

[ForceActorValue - Actor](/wiki/ForceActorValue_-_Actor)

### See Also

- [Stats List](/wiki/Stats_List)
- [[getactorvalue|GetActorValue]]
- [[getactorvalueinfo|GetActorValueInfo]]
- [[getbaseactorvalue|GetBaseActorValue]]
- [[modactorvalue|ModActorValue]]
- [[restoreactorvalue|RestoreActorValue]]
- [[setactorvalue|SetActorValue]]

