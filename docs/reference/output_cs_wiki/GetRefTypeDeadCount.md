---
id: getreftypedeadcount
title: GetRefTypeDeadCount
source_url: https://ck.uesp.net/wiki/GetRefTypeDeadCount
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
  title: Reference
  anchor: '#reference'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: getreftypealivecount
  text: GetRefTypeAliveCount
- target_id: getlocaliasreftypealivecount
  text: GetLocAliasRefTypeAliveCount
- target_id: getlocaliasreftypedeadcount
  text: GetLocAliasRefTypeDeadCount
- target_id: getreftypedeadcount-location
  text: GetRefTypeDeadCount - Location
---

## Description

**GetRefTypeDeadCount** returns the number of currently dead references of specified RefType in a specified location.

NOTE: This checks references whose editor location is the locaiton only. It does NOT check for things that have "wandered" into it from elsewhere.

## Syntax

```
GetRefTypeDeadCount LocationID RefTypeID
```

## Examples

## See Also

- [[getreftypealivecount|GetRefTypeAliveCount]]
- [[getlocaliasreftypealivecount|GetLocAliasRefTypeAliveCount]]
- [[getlocaliasreftypedeadcount|GetLocAliasRefTypeDeadCount]]

## Reference

## Papyrus Version

[[getreftypedeadcount-location|GetRefTypeDeadCount - Location]]

