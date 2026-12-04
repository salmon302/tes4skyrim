---
id: showmap
title: ShowMap
source_url: https://ck.uesp.net/wiki/ShowMap
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Example
  anchor: '#example'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: disable
  text: Disable
---

Adds the specified map marker to the World Map, optionally allowing fast-travel there.

- Once a Map Marker has been added to the player's map, it cannot be removed. Once a location has been 'unlocked' for fast-travel, it cannot be 'locked' again.
  - As a workaround, you can [[disable|Disable]] a Map Marker, which removes it from the map entirely.
- For testing purposes, 'tmm 1' (which enables *all* Map Markers) is usually much faster and easier.

## Syntax

```
ShowMap MapMarkerID [EnableFastTravel=0]
```

## Example

```
ShowMap FellglowKeepMapMarkerRef   ;Add Fellglow Keep's Map Marker to the World Map, but do not allow Fast Travel there.
ShowMap FellglowKeepMapMarkerRef 1 ;Add Fellglow Keep's Map Marker to the World Map, and allow Fast Travel there.
```

## Papyrus Version

[AddToMap - ObjectReference](/wiki/AddToMap_-_ObjectReference)

