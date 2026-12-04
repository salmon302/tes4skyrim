---
id: getreftypealivecount-location
title: GetRefTypeAliveCount - Location
source_url: https://ck.uesp.net/wiki/GetRefTypeAliveCount_-_Location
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
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: getreftypedeadcount-location
  text: GetRefTypeDeadCount - Location
---

**Member of:** [Location Script](/wiki/Location_Script)

Obtains the number of alive enabled references matching the specified reference type in this location.

NOTE: This checks references whose editor location is the locaiton only. It does NOT check for things that have "wandered" into it from elsewhere. It also does not check disabled refs.

## Syntax

```
int Function GetRefTypeAliveCount(LocationRefType akRefType) native
```

## Parameters

- akRefType: The [LocationRefType](/wiki/LocationRefType_Script) to search for.

## Return Value

The number of alive enabled references in the location that have the specified location ref type.

## Examples

```
; Obtain the number of alive ferrets in the location
int ferretCount = MyHouseProperty.GetRefTypeAliveCount(FerretRefTypeProperty)
```

## Notes

There seems to be a bug with this function, causing it to return twice the amount of actual alive refs in a cell, until the .esp is merged in the masterfile. To work around this problem, simply add /2 at the end of the function, and undo this again if you're working with a masterfile.

## See Also

- [Location Script](/wiki/Location_Script)
- [[getreftypedeadcount-location|GetRefTypeDeadCount - Location]]

