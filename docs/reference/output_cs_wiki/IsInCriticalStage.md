---
id: isincriticalstage
title: IsInCriticalStage
source_url: https://ck.uesp.net/wiki/IsInCriticalStage
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 3
  title: Syntax
  anchor: '#syntax'
- level: 3
  title: Examples
  anchor: '#examples'
- level: 3
  title: See Also
  anchor: '#see-also'
outbound_links: []
---

**IsInCriticalStage** returns 1 if the reference is in the specified critical effect stage. The possible Critical Stages are:

- None
- GooStart
- GooEnd
- DisintegrateStart
- DisintegrateEnd

### Syntax

```
IsInCriticalStage CriticalStage
```

### Examples

```
IsInCriticalStage DisintegrateStart
```

### See Also

[SetCriticalStage](/wiki/SetCriticalStage)

