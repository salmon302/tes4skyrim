---
id: getlocaliasreftypealivecount
title: GetLocAliasRefTypeAliveCount
source_url: https://ck.uesp.net/wiki/GetLocAliasRefTypeAliveCount
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: getreftypealivecount
  text: GetRefTypeAliveCount
- target_id: getreftypedeadcount
  text: GetRefTypeDeadCount
- target_id: getlocaliasreftypedeadcount
  text: GetLocAliasRefTypeDeadCount
- target_id: getreftypealivecount-location
  text: GetRefTypeAliveCount - Location
---

GetLocAliasRefTypeAliveCount is the Alias version of [[getreftypealivecount|GetRefTypeAliveCount]]. It returns the number of currently living references of specified RefType in the [Location Alias](/wiki/Location_Alias) passed to this function.

**NOTE:** This checks references whose Editor Location is the Location only. It does NOT check for things that have "wandered" in from elsewhere.

## See Also

- [[getreftypealivecount|GetRefTypeAliveCount]]
- [[getreftypedeadcount|GetRefTypeDeadCount]]
- [[getlocaliasreftypedeadcount|GetLocAliasRefTypeDeadCount]]

## Papyrus Version

[[getreftypealivecount-location|GetRefTypeAliveCount - Location]]

