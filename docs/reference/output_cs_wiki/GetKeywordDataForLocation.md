---
id: getkeyworddataforlocation
title: GetKeywordDataForLocation
source_url: https://ck.uesp.net/wiki/GetKeywordDataForLocation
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
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: setkeyworddataforlocation
  text: SetKeywordDataForLocation
- target_id: setkeyworddata-location
  text: Papyrus Function
- target_id: location
  text: Location
- target_id: keyword
  text: Keyword
- target_id: getkeyworddataforcurrentlocation
  text: GetKeywordDataForCurrentLocation
- target_id: getkeyworddata-location
  text: GetKeywordData - Location
---

## Description

The [[setkeyworddataforlocation|SetKeywordDataForLocation]] Console Command (or the equivalent [[setkeyworddata-location|Papyrus Function]]) can be used to store a float on a [[location|Location]]'s [[keyword|Keyword]].

GetKeywordDataForLocation returns this value, if any. It otherwise returns 0.

## Syntax

```
GetKeywordDataForLocation <Location> <Keyword>
```

## Examples

```
SetKeywordDataForLocation BarleydarkFarmLocation CWCost 10
GetKeywordDataForLocation BarleydarkFarmLocation CWCost    ;Returns 10
```

```
GetKeywordDataForLocation RiftHoldLocation CWOwner ; Returns: 1 for Imperials, 2 for Stormcloaks, 3 for Both, and maybe 0 for None
```

## See Also

- [[setkeyworddataforlocation|SetKeywordDataForLocation]]
- [[getkeyworddataforcurrentlocation|GetKeywordDataForCurrentLocation]]

## Papyrus Version

[[getkeyworddata-location|GetKeywordData - Location]]

