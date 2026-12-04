---
id: isstagedone-quest
title: IsStageDone - Quest
source_url: https://ck.uesp.net/wiki/IsStageDone_-_Quest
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
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: getcurrentstageid-quest
  text: GetCurrentStageID()
---

**Member of:** [Quest Script](/wiki/Quest_Script)

Obtains whether the specified quest stage is done or not.

A stage is "done" if it has ever been visited with the [SetCurrentStageID](/wiki/SetCurrentStageID_-_Quest) or [SetStage](/wiki/SetCurrentStageID_-_Quest) functions.

`GetStageDone` is an alias for `IsStageDone`.

## Syntax

```
bool Function IsStageDone(int aiStage) native
bool Function GetStageDone(int aiStage)
  return IsStageDone(aiStage)
EndFunction
```

## Parameters

- aiStage: The stage to check.

## Return Value

Whether the passed-in stage is done or not.

## Examples

```
; is stage 20 done in the main quest?
bool mainQuestStage20Done = MainQuestProperty.IsStageDone(20)
```

```
; Prints a debug message if the side quest has completed stage 10
if (SideQuestProperty.GetStageDone(10))
  Debug.Trace("The side quest has finished stage 10!")
endIf
```

## Notes

- `IsStageDone` returns `true` for the current quest stage, even while the quest fragment scripts for the current stage have not yet completed.
- A stage is not considered "done" if it has not been explicitly visited, even if its stage number is lower than the current stage number.
- Assume you have a quest with stages 0, 10, 20, 30, 40, 50, and 60. You call `SetStage` for stages 0, 40, 20, and 60, in that order. See the following table for the result that `IsStageDone` will return after the final `SetStage` (to stage 60) has been completed:

| IsStageDone | Result |
| --- | --- |
| 0 | true |
| 10 | false |
| 20 | true |
| 30 | false |
| 40 | true |
| 50 | false |
| 60 | true |

Even though `[[getcurrentstageid-quest|GetCurrentStageID()]]` will return 60, `IsStageDone` will return false for stages 10, 30, and 50, because these stages have not yet been visited. If you subsequently call `SetStage(30)`, the result of `GetCurrentStageID` will still be 60, but `IsStageDone(30)` will now return true.

## See Also

- [Quest Script](/wiki/Quest_Script)
- [[getcurrentstageid-quest|GetCurrentStageID - Quest]]
- [SetCurrentStageID - Quest](/wiki/SetCurrentStageID_-_Quest)

