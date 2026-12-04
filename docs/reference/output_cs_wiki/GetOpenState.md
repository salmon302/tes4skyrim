---
id: getopenstate
title: GetOpenState
source_url: https://ck.uesp.net/wiki/GetOpenState
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: setopenstate
  text: SetOpenState
- target_id: getopenstate-objectreference
  text: ObjectReference.GetOpenState (Papyrus)
---

Returns the Open State of an animating door:

:   0 = None (not a door)
:   1 = Open
:   2 = Opening
:   3 = Closed
:   4 = Closing

***Note that these are not the same values as those used by [[setopenstate|SetOpenState]].***

## Syntax

```
GetOpenState
```

## Papyrus Version

[[getopenstate-objectreference|ObjectReference.GetOpenState (Papyrus)]]

