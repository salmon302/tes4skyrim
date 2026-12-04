---
id: restoreactorvalue
title: RestoreActorValue
source_url: https://ck.uesp.net/wiki/RestoreActorValue
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Description
  anchor: '#description'
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Examples
  anchor: '#examples'
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Reference
  anchor: '#reference'
outbound_links:
- target_id: getactorvalue
  text: GetActorValue
- target_id: forceactorvalue
  text: ForceActorValue
- target_id: getactorvalueinfo
  text: GetActorValueInfo
- target_id: getbaseactorvalue
  text: GetBaseActorValue
- target_id: modactorvalue
  text: ModActorValue
- target_id: setactorvalue
  text: SetActorValue
---

## Description

**RestoreActorValue** is called on a Reference and takes two parameters, an ActorValue and a value. The Function alters the damage modifier of a given actor value. The damage modifier is always a negative number, or zero if there is no damage to the actor value. RestoreActorValue will increase the modifier by the given amount or to 0.

## Syntax

```
[ActorREF.]RestoreActorValue ActorValue value
   or
[ActorREF.]RestoreAV ActorValue value
```

## Examples

```
BuddyRef.RestoreActorValue Health 20
```

If Buddy has 10 points of health, adds 0 to the damage modifier, because it cannot go above zero [[getactorvalue|GetActorValue]] health returns 10.

## Notes

- Function also accepts floating point numbers.

## Papyrus Version

[RestoreActorValue - Actor](/wiki/RestoreActorValue_-_Actor)

## See Also

[Stats List](/wiki/Stats_List)
[DamageActorValue](/wiki/DamageActorValue)
[[forceactorvalue|ForceActorValue]]
[[getactorvalue|GetActorValue]]
[[getactorvalueinfo|GetActorValueInfo]]
[[getbaseactorvalue|GetBaseActorValue]]
[[modactorvalue|ModActorValue]]
[[setactorvalue|SetActorValue]]

## Reference

None provided.

