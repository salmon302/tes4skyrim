---
id: getgraphvariableint
title: GetGraphVariableInt
source_url: https://ck.uesp.net/wiki/GetGraphVariableInt
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Parameters
  anchor: '#parameters'
- level: 2
  title: Return Value
  anchor: '#return-value'
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: list-of-animation-variables
  text: List of Animation Variables.
- target_id: getgraphvariablefloat
  text: GetGraphVariableFloat
- target_id: getanimationvariableint-objectreference
  text: GetAnimationVariableInt - ObjectReference
- target_id: getanimationvariablebool-objectreference
  text: GetAnimationVariableBool - ObjectReference
- target_id: getanimationvariablefloat-objectreference
  text: GetAnimationVariableFloat - ObjectReference
---

Gets the value of a variable on the reference's animation graph - Int/Bool version.

## Parameters

- String: The name of the variable to read from the graph.

## Return Value

The variable's current value.

## Notes

- This condition function can be used on boolean variables as well.
  - Returns 1 for TRUE and 0 for FALSE

- A full list of variables can be found here : [[list-of-animation-variables|List of Animation Variables.]]

- External discussion thread is available [here.](http://forums.bethsoft.com/topic/1360112-full-dump-of-all-animation-variables/)

## See Also

- [[getgraphvariablefloat|GetGraphVariableFloat]]

## Papyrus Version

- [[getanimationvariableint-objectreference|GetAnimationVariableInt - ObjectReference]]
- [[getanimationvariablebool-objectreference|GetAnimationVariableBool - ObjectReference]]
- [[getanimationvariablefloat-objectreference|GetAnimationVariableFloat - ObjectReference]]

