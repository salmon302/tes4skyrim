---
id: iscompleted-quest
title: IsCompleted - Quest
source_url: https://ck.uesp.net/wiki/IsCompleted_-_Quest
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Parameters
  anchor: '#parameters'
- level: 2
  title: Return Value
  anchor: '#return-value'
- level: 2
  title: Examples
  anchor: '#examples'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links: []
---

**Member of:** [Quest Script](/wiki/Quest_Script)

Checks to see if this quest is completed.

## Syntax

```
bool Function IsCompleted() native
```

## Parameters

None.

## Return Value

Whether this quest is completed or not.

## Examples

```
; Has the player completed the main quest?
if (MainQuestProperty.IsCompleted())
  Debug.Trace("The main quest is completed")
endIf
```

## See Also

- [Quest Script](/wiki/Quest_Script)
- [CompleteQuest - Quest](/wiki/CompleteQuest_-_Quest)

