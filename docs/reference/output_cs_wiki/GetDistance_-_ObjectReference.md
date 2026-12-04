---
id: getdistance-objectreference
title: GetDistance - ObjectReference
source_url: https://ck.uesp.net/wiki/GetDistance_-_ObjectReference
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
- target_id: unit
  text: units
---

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Calculates the distance in [[unit|units]] between this object and the passed in one.

## Syntax

```
float Function GetDistance(ObjectReference akOther) native
```

## Parameters

- akOther: The object to find the distance to.

## Return Value

The distance between this object and the other one. (Objects should be in the same interior, or same worldspace, otherwise this will be a very large number)

## Examples

```
; Find out how far away the player is from the chest (assuming they are in the same interior or worldspace)
Debug.Trace("Player is " + Game.GetPlayer().GetDistance(Chest) + " units away from the chest")
```

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)

