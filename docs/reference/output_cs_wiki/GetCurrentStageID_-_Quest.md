---
id: getcurrentstageid-quest
title: GetCurrentStageID - Quest
source_url: https://ck.uesp.net/wiki/GetCurrentStageID_-_Quest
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
outbound_links:
- target_id: isstagedone-quest
  text: IsStageDone - Quest
---

**Member of:** [Quest Script](/wiki/Quest_Script)

Obtains the highest completed stage in this quest.

## Syntax

```
int Function GetCurrentStageID() native
int Function GetStage()
  return GetCurrentStageID()
EndFunction
```

## Parameters

None.

## Return Value

The highest completed stage in this quest.

## Examples

```
; Obtains the current stage
int mainQuestStage = MainQuestProperty.GetCurrentStageID()
```

```
; Obtains the current stage
int sideQuestStage = SideQuestProperty.GetStage()
```

## See Also

- [Quest Script](/wiki/Quest_Script)
- [[isstagedone-quest|IsStageDone - Quest]]
- [SetCurrentStageID - Quest](/wiki/SetCurrentStageID_-_Quest)

