---
id: isalarmed-actor
title: IsAlarmed - Actor
source_url: https://ck.uesp.net/wiki/IsAlarmed_-_Actor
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
- target_id: actor-script
  text: Actor Script
---

**Member of:** [[actor-script|Actor Script]]

Is this actor currently alarmed?

## Syntax

```
bool Function IsAlarmed() native
```

## Parameters

None.

## Return Value

Whether this actor is currently alarmed or not.

## Examples

```
; Is Nate currently alarmed?
bool nateIsAlarmed = Nate.IsAlarmed()
```

## See Also

- [[actor-script|Actor Script]]
- [SendAssaultAlarm - Actor](/wiki/SendAssaultAlarm_-_Actor)
- [SendTrespassAlarm - Actor](/wiki/SendTrespassAlarm_-_Actor)
- [StopCombatAlarm - Actor](/wiki/StopCombatAlarm_-_Actor)
- [SendStealAlarm - ObjectReference](/wiki/SendStealAlarm_-_ObjectReference)

