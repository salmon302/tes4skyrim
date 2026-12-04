---
id: getmapmarkervisible
title: GetMapMarkerVisible
source_url: https://ck.uesp.net/wiki/GetMapMarkerVisible
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: showmap
  text: ShowMap
---

This condition checks whether the "subject" reference is a map marker, and checks the marker state.

Return values

| Number | Meaning |
| --- | --- |
| 0 | The reference is not a map marker, or the marker is not visible on the map. |
| 1 | The marker is visible on the map, but the player can't fast-travel there yet. This can occur if they were shown the map location, but have never traveled to it. |
| 2 | The marker is visible on the map, and it's available for fast-travel. |

## See Also

- [[showmap|ShowMap]]

