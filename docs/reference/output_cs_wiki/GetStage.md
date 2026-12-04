---
id: getstage
title: GetStage
source_url: https://ck.uesp.net/wiki/GetStage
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
- target_id: getstagedone
  text: GetStageDone
- target_id: setstage
  text: SetStage
---

**Syntax:**

```
GetStage QuestID
```

**Example:**

```
GetStage MS01
```

Gets the highest completed quest stage. For example, if stages 10, 30, and 75 were completed, GetStage would return 75. Even when stage 30 is completed after stage 75, GetStage will still return 75 (i.e. the highest one). If you need to know if a certain quest stage is completed, use [[getstagedone|GetStageDone]] instead.

## See Also

- [[setstage|SetStage]]
- [[getstagedone|GetStageDone]]

## Papyrus Version

[Quest.GetStage (Papyrus)](/wiki/Quest.GetStage_(Papyrus))

