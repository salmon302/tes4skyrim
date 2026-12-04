---
id: isinlist
title: IsInList
source_url: https://ck.uesp.net/wiki/IsInList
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
outbound_links:
- target_id: getincurrentlocformlist
  text: GetInCurrentLocFormList
- target_id: isweaponinlist
  text: IsWeaponInList
---

## Description

**\*IsInList** This function takes a FormList as a parameter and returns 1 if the reference's base object is a member of the FormList or 0 if it is not.

## Syntax

```
IsInList FormListREF
```

## Examples

```
IsInList FormList1
```

## Notes

This seems not to work for locations. To use with a FormList of locations, even if the condition is checked on a location, see [[getincurrentlocformlist|GetInCurrentLocFormList]]

## See Also

- [[isweaponinlist|IsWeaponInList]]
- [[getincurrentlocformlist|GetInCurrentLocFormList]]

