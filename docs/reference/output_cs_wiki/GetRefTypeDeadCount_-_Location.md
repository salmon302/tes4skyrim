---
id: getreftypedeadcount-location
title: GetRefTypeDeadCount - Location
source_url: https://ck.uesp.net/wiki/GetRefTypeDeadCount_-_Location
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Parameters
  anchor: '#parameters'
- level: 2
  title: Return Value
  anchor: '#return-value'
- level: 2
  title: Examples
  anchor: '#examples'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: getreftypealivecount-location
  text: GetRefTypeAliveCount - Location
---

**Member of:** [Location Script](/wiki/Location_Script)

Obtains the number of dead enabled references matching the specified reference type in this location.

NOTE: This checks references whose editor location is the locaiton only. It does NOT check for things that have "wandered" into it from elsewhere. It also only checks enabled refs.

## Syntax

```
int Function GetRefTypeDeadCount(LocationRefType akRefType) native
```

## Parameters

- akRefType: The [LocationRefType](/wiki/LocationRefType_Script) to search for.

## Return Value

The number of dead enabled references in the location that have the specified location ref type.

## Examples

```
; Obtain the number of dead clowns in the location
int clownCount = MyHouseProperty.GetRefTypeDeadCount(ClownRefTypeProperty)
```

## See Also

- [Location Script](/wiki/Location_Script)
- [[getreftypealivecount-location|GetRefTypeAliveCount - Location]]

