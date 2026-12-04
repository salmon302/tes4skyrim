---
id: getincurrentlocformlist
title: GetInCurrentLocFormList
source_url: https://ck.uesp.net/wiki/GetInCurrentLocFormList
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
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Papyrus Functions
  anchor: '#papyrus-functions'
- level: 2
  title: Notes
  anchor: '#notes'
outbound_links:
- target_id: location
  text: Location
- target_id: getincurrentloc
  text: GetInCurrentLoc
- target_id: isinlist
  text: IsInList
- target_id: ischild-location
  text: IsChild - Location
---

## Description

GetInCurrentLocFormList returns 1 if the location is (or has a parent location) in the supplied list of locations.

## Syntax

```
GetInCurrentLocFormList  FormList
```

## Examples

```
GetInCurrentLocFormList FormListLOC ;returns true if location is in the FormListLOC or has a parent location in the list.
```

## See Also

- [[location|Location]]
- [[getincurrentloc|GetInCurrentLoc]]
- [[isinlist|IsInList]]

## Papyrus Functions

- [[ischild-location|IsChild - Location]]

## Notes

- Tested as a condition for a location alias. Will probably work for references as the other location related conditions but confirmation needed.

