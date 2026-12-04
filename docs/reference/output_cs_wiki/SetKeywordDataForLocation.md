---
id: setkeyworddataforlocation
title: SetKeywordDataForLocation
source_url: https://ck.uesp.net/wiki/SetKeywordDataForLocation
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
- target_id: setkeyworddata-location
  text: Papyrus Function
- target_id: location
  text: Location
- target_id: keyword
  text: Keyword
- target_id: getkeyworddataforlocation
  text: GetKeywordDataForLocation
- target_id: getkeyworddataforcurrentlocation
  text: GetKeywordDataForCurrentLocation
---

## Description

SetKeywordDataForLocation (or the equivalent [[setkeyworddata-location|Papyrus Function]]) can be used to store a float on a [[location|Location]]'s [[keyword|Keyword]]. After storing this value, you can use [[getkeyworddataforlocation|GetKeywordDataForLocation]] to retrieve it.

## Syntax

```
SetKeywordDataForLocation <Location> <Keyword> <Float Value>
```

## Examples

```
SetKeywordDataForLocation BarleydarkFarmLocation CWCost 10
GetKeywordDataForLocation BarleydarkFarmLocation CWCost    ;Returns 10
```

## See Also

- [[getkeyworddataforlocation|GetKeywordDataForLocation]]
- [[getkeyworddataforcurrentlocation|GetKeywordDataForCurrentLocation]]

## Papyrus Version

[[setkeyworddata-location|SetKeywordData - Location]]

