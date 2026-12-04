---
id: getlocaliasreftypedeadcount
title: GetLocAliasRefTypeDeadCount
source_url: https://ck.uesp.net/wiki/GetLocAliasRefTypeDeadCount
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
- target_id: getreftypedeadcount
  text: GetRefTypeDeadCount
- target_id: getreftypealivecount
  text: GetRefTypeAliveCount
- target_id: getlocaliasreftypealivecount
  text: GetLocAliasRefTypeAliveCount
- target_id: getreftypedeadcount-location
  text: GetRefTypeDeadCount - Location
---

GetLocAliasRefTypeDeadCount is the [Alias](/wiki/Alias) version of [[getreftypedeadcount|GetRefTypeDeadCount]]. It returns the number of currently dead references of specified RefType in the location of the Alias passed to this function.

*NOTE: This checks references whose Editor Location is the Location only. It does NOT check for things that have "wandered" into it from elsewhere.*

## See Also

- [[getreftypealivecount|GetRefTypeAliveCount]]
- [[getreftypedeadcount|GetRefTypeDeadCount]]
- [[getlocaliasreftypealivecount|GetLocAliasRefTypeAliveCount]]

## Papyrus Version

[[getreftypedeadcount-location|GetRefTypeDeadCount - Location]]

