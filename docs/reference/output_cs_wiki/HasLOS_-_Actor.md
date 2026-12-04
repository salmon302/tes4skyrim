---
id: haslos-actor
title: HasLOS - Actor
source_url: https://ck.uesp.net/wiki/HasLOS_-_Actor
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

Checks to see if this actor has line-of-sight to the target object. Note that only the player can get line-of-sight to a non-actor.

If called on the player, HasLOS clips the line-of-sight check to the camera, so HasLOS will return false if the camera cannot see the object (even if there is a clear line-of-sight outside the camera's view). Also, three picks will be made at top, middle, and bottom. If **any** of the picks are unobstructed then HasLOS will return true.

## Syntax

```
bool Function HasLOS(ObjectReference akOther) native
```

## Parameters

- akOther: The object to check line-of-sight to.

## Return Value

True if this actor has line-of-sight to the object.

## Examples

```
; Can the player see bob?
if (Game.GetPlayer().HasLOS(Bob_Alias.GetReference()))
  Debug.Trace("The player can see Bob")
endIf
```

## See Also

- [[actor-script|Actor Script]]
- [OnGainLOS - Form](/wiki/OnGainLOS_-_Form)
- [OnLostLOS - Form](/wiki/OnLostLOS_-_Form)

