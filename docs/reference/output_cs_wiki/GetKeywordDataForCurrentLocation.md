---
id: getkeyworddataforcurrentlocation
title: GetKeywordDataForCurrentLocation
source_url: https://ck.uesp.net/wiki/GetKeywordDataForCurrentLocation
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
  title: Example
  anchor: '#example'
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: setkeyworddataforlocation
  text: SetKeywordDataForLocation
- target_id: location
  text: Location
- target_id: keyword
  text: Keyword
- target_id: getkeyworddataforlocation
  text: GetKeywordDataForLocation
- target_id: getkeyworddata-location
  text: GetKeywordData - Location
---

## Description

The [[setkeyworddataforlocation|SetKeywordDataForLocation]] Console Command can be used to store a float on a [[location|Location]]'s [[keyword|Keyword]].

GetKeywordDataForCurrentLocation returns this value for the current location of the subject, if any. It otherwise returns 0.

## Syntax

```
GetKeywordDataForCurrentLocation <Keyword>
```

## Example

```
SetKeywordDataForLocation BarleyDarkFarmLocation CWCost 10
GetKeywordDataForCurrentLocation CWCost ; Returns 10 if the subject is in BarleyDarkFarmLocation
```

## See Also

- [[getkeyworddataforlocation|GetKeywordDataForLocation]]
- [[setkeyworddataforlocation|SetKeywordDataForLocation]]

## Papyrus Version

[[getkeyworddata-location|GetKeywordData - Location]]

