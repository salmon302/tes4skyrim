---
id: getbaseactorvalue-actor
title: GetBaseActorValue - Actor
source_url: https://ck.uesp.net/wiki/GetBaseActorValue_-_Actor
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
- target_id: getactorvalue-actor
  text: GetActorValue - Actor
- target_id: getactorvaluepercentage-actor
  text: GetActorValuePercentage - Actor
---

**Member of:** [[actor-script|Actor Script]]

Gets the base value of the specified actor value from the actor.

## Syntax

```
float Function GetBaseActorValue(string asValueName) native
float Function GetBaseAV(string asValueName)
  return GetBaseActorValue(asValueName)
EndFunction
```

## Parameters

- asValueName: The name of the actor value to get the base value of. [Actor Value List](/wiki/Actor_Value_List)

## Return Value

The base value of the requested actor value.

## Examples

```
; Obtain the player's base health actor value
int playersHealth = Game.GetPlayer().GetBaseActorValue("health")
```

```
; Obtain Bob's base health actor value
int bobsHealth = Bob.GetBaseAV("Health")
```

## Notes

- To get the current value instead of the base value see [[getactorvalue-actor|GetActorValue - Actor]].
- GetBaseActorValue - Actor returns the possible max value of a stat BEFORE buffs. To get the player's current percent of a stat after buffs (with examples how to get the max buffed value or a percent of the max buffed value of a stat as well), see [[getactorvaluepercentage-actor|GetActorValuePercentage - Actor]]
- This returns the value of an actor value as seen in the editor, as well as any changes made to it via skill ups, leveling up(health, etc), or even through the console.

## See Also

- [[getactorvalue-actor|GetActorValue - Actor]]
- [[getactorvaluepercentage-actor|GetActorValuePercentage - Actor]]
- [DamageActorValue - Actor](/wiki/DamageActorValue_-_Actor)
- [ModActorValue - Actor](/wiki/ModActorValue_-_Actor)
- [ForceActorValue - Actor](/wiki/ForceActorValue_-_Actor)
- [RestoreActorValue - Actor](/wiki/RestoreActorValue_-_Actor)
- [SetActorValue - Actor](/wiki/SetActorValue_-_Actor)
- [Actor Value List](/wiki/Actor_Value_List)
- [[actor-script|Actor Script]]

