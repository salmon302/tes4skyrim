---
id: getanimationvariablefloat-objectreference
title: GetAnimationVariableFloat - ObjectReference
source_url: https://ck.uesp.net/wiki/GetAnimationVariableFloat_-_ObjectReference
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
- target_id: getanimationvariablebool-objectreference
  text: GetAnimationVariableBool - ObjectReference
- target_id: getanimationvariableint-objectreference
  text: GetAnimationVariableInt - ObjectReference
---

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Gets the value of a variable on the reference's animation graph - Float version.

## Syntax

```
float Function GetAnimationVariableFloat(string asVariableName) native
```

## Parameters

- asVariableName: The name of the variable to read from the graph.

## Return Value

The variable's current value.

## Examples

```
Debug.Trace("Current movement speed: " + Game.GetPlayer().GetAnimationVariableFloat("Speed"))
```

## Notes

See talk page for a full list of the animation variables for this function.

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [[getanimationvariablebool-objectreference|GetAnimationVariableBool - ObjectReference]]
- [[getanimationvariableint-objectreference|GetAnimationVariableInt - ObjectReference]]
- [SetAnimationVariableBool - ObjectReference](/wiki/SetAnimationVariableBool_-_ObjectReference)
- [SetAnimationVariableInt - ObjectReference](/wiki/SetAnimationVariableInt_-_ObjectReference)
- [SetAnimationVariableFloat - ObjectReference](/wiki/SetAnimationVariableFloat_-_ObjectReference)

