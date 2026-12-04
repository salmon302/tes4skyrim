---
id: isrunning-quest
title: IsRunning - Quest
source_url: https://ck.uesp.net/wiki/IsRunning_-_Quest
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
outbound_links: []
---

**Member of:** [Quest Script](/wiki/Quest_Script)

Checks to see if this quest is running or not.

## Syntax

```
bool Function IsRunning() native
```

## Parameters

None.

## Return Value

Whether this quest is running or not.

## Examples

```
; Is the main quest running?
if (MainQuestProperty.IsRunning())
  Debug.Trace("The main quest is running")
endIf
```

## Notes

- If the quest has a startup stage, IsRunning() remains false until the fragment scripts of this stage end their execution.

## See Also

- [Quest Script](/wiki/Quest_Script)
- [Stop - Quest](/wiki/Stop_-_Quest)

