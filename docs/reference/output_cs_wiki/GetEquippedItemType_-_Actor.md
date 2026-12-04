---
id: getequippeditemtype-actor
title: GetEquippedItemType - Actor
source_url: https://ck.uesp.net/wiki/GetEquippedItemType_-_Actor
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

Gets the type of item the actor currently has equipped in the specified hand.

## Syntax

```
int Function GetEquippedItemType(int aiHand) native
```

## Parameters

- aiHand: The hand to get the type from.
  - One of the following values is acceptable:
    - 0: Left hand
    - 1: Right hand

## Return Value

The type of item equipped in the specified hand, which is one of the following values:

- 0: Nothing (Hand to hand)
- 1: One-handed sword
- 2: One-handed dagger
- 3: One-handed axe
- 4: One-handed mace
- 5: Two-handed sword
- 6: Two-handed axe/mace
- 7: Bow
- 8: Staff
- 9: Magic spell/Scroll
- 10: Shield
- 11: Torch
- 12: Crossbow

## Examples

```
; Does Bob have a bow in his left hand?
if (Bob.GetEquippedItemType(0) == 7) ; 7 is a bow
  Debug.Trace("Bob has a bow in his left hand")
endIf
```

## See Also

- [[actor-script|Actor Script]]

