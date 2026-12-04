---
id: getquestcompleted
title: GetQuestCompleted
source_url: https://ck.uesp.net/wiki/GetQuestCompleted
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Note
  anchor: '#note'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: getstagedone
  text: GetStageDone
- target_id: iscompleted-quest
  text: IsCompleted - Quest
---

**Syntax:**

```
GetQuestCompleted QuestID
```

**Example:**

```
GetQuestCompleted MS01
```

Returns 0 if a quest has not yet been completed, 1 if it has.

## Note

Using "GetQuestCompleted" doesn't check if the player failed the quest or not, as the quest is still "complete" regardless of if the player failed. The [[getstagedone|GetStageDone]] condition should be used to check if the player succeeded or failed the quest instead.

## Papyrus Version

[[iscompleted-quest|IsCompleted - Quest]]

