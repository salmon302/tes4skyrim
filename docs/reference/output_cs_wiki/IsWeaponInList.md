---
id: isweaponinlist
title: IsWeaponInList
source_url: https://ck.uesp.net/wiki/IsWeaponInList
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
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Reference
  anchor: '#reference'
outbound_links:
- target_id: isinlist
  text: IsInList
---

## Description

**IsWeaponInList** Determines if the current weapon in the form list. It is called on a reference (should have a container) and takes a form list as the parameter.

## Syntax

```
[ActorREF].IsWeaponInList FormList
```

**NOTE:** Use of this as a console command appears to be deprecated.

## Examples

```
if BuddyRef.IsWeaponInList GunsList == 1
```

Returns true if Buddy's current weapon is in the list.

## Notes

- None at this time

## See Also

[[isinlist|IsInList]]

## Reference

None provided.

