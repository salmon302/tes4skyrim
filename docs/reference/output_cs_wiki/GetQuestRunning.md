---
id: getquestrunning
title: GetQuestRunning
source_url: https://ck.uesp.net/wiki/GetQuestRunning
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
- target_id: startquest
  text: StartQuest
- target_id: stopquest
  text: StopQuest
- target_id: isrunning-quest
  text: IsRunning - Quest
---

**Syntax:**

```
GetQuestRunning QuestID
```

or

```
GetQR QuestID
```

**Example:**

```
GetQuestRunning MS01
```

Returns 1 if the quest if currently running, 0 if it is not.

## See Also

[[startquest|StartQuest]]
[[stopquest|StopQuest]]

## Papyrus Version

[[isrunning-quest|IsRunning - Quest]]

