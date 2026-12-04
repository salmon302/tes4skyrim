---
id: getactorvalue-actor
title: GetActorValue - Actor
source_url: https://ck.uesp.net/wiki/GetActorValue_-_Actor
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
- target_id: actor-script
  text: Actor Script
- target_id: getbaseactorvalue-actor
  text: GetBaseActorValue - Actor
- target_id: getactorvaluepercentage-actor
  text: GetActorValuePercentage - Actor
---

**Member of:** [[actor-script|Actor Script]]

Gets the specified actor value from the actor.

## Syntax

```
float Function GetActorValue(string asValueName) native
float Function GetAV(string asValueName)
  return GetActorValue(asValueName)
EndFunction
```

## Parameters

- asValueName: The name of the actor value to get the value of. [Actor Value List](/wiki/Actor_Value_List)

## Return Value

The value of the requested actor value.

## Examples

```
; Obtain the player's current health actor value
Float fPlayerHealth = Game.GetPlayer().GetActorValue("Health")
```

```
; Obtain Bob's current Sneak actor value
Float fBobSneak = Bob.GetAV("Sneak")
```

## Notes

- GetActorValue is slightly faster than GetAV as it is native.
- This function returns the current value as opposed to the base (maximum) value. To get the base value see [[getbaseactorvalue-actor|GetBaseActorValue - Actor]].

## See Also

- [[getbaseactorvalue-actor|GetBaseActorValue - Actor]]
- [[getactorvaluepercentage-actor|GetActorValuePercentage - Actor]]
- [GetActorValueMax - Actor](/wiki/GetActorValueMax_-_Actor)
- [DamageActorValue - Actor](/wiki/DamageActorValue_-_Actor)
- [ModActorValue - Actor](/wiki/ModActorValue_-_Actor)
- [ForceActorValue - Actor](/wiki/ForceActorValue_-_Actor)
- [RestoreActorValue - Actor](/wiki/RestoreActorValue_-_Actor)
- [SetActorValue - Actor](/wiki/SetActorValue_-_Actor)
- [Actor Value List](/wiki/Actor_Value_List)
- [[actor-script|Actor Script]]

