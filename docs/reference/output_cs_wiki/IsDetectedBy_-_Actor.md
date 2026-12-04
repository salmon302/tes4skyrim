---
id: isdetectedby-actor
title: IsDetectedBy - Actor
source_url: https://ck.uesp.net/wiki/IsDetectedBy_-_Actor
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
---

**Member of:** [[actor-script|Actor Script]]

Is this actor currently detected by the other one?

## Syntax

```
bool Function IsDetectedBy(Actor akOther) native
```

## Parameters

- akOther: The actor who may have detected us.

## Return Value

Whether this actor is currently detected by the other one or not.

## Examples

```
; Is the player detected by Nate?
bool nateSeesUs = Game.GetPlayer().IsDetectedBy(Nate)
```

## Notes

For an actor that isn’t hostile (ie wouldn’t attack the other), the first time you “poke” an actor asking about his detection, it essentially “wakes up” detection running on that actor but doesn’t actually check until the next time you poke him for detection. If you don’t poke him fast enough the second time, you’ll just “wake him up" again.

If you do it every second it should work.

## See Also

- [[actor-script|Actor Script]]

