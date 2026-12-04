---
id: gettimedead
title: GetTimeDead
source_url: https://ck.uesp.net/wiki/GetTimeDead
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Notes
  anchor: '#notes'
outbound_links: []
---

**Syntax:**

```
GetTimeDead
```

Returns the time (in hours) that the calling actor has been dead. For example, if BossBanditRef has been dead for 3.5 hours, BossBanditRef.GetTimeDead would return 3.5.

## Notes

- Will return 0 on actors with the Starts Dead flag checked on the reference.

