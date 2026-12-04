---
id: isequipped-actor
title: IsEquipped - Actor
source_url: https://ck.uesp.net/wiki/IsEquipped_-_Actor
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
- target_id: getequippeditemtype-actor
  text: GetEquippedItemType()
---

**Member of:** [[actor-script|Actor Script]]

Does the actor have the specified item equipped?

## Syntax

```
bool Function IsEquipped(Form akItem) native
```

## Parameters

- akItem: The item to check for. If a FormList, checks if any form in the list is equipped.

## Return Value

If the actor has the item equipped or not.

## Examples

```
; Does the player have the uber sword equipped?
if (Game.GetPlayer().IsEquipped(UberSwordProperty))
  Debug.Trace("The player has the uber sword equipped")
endIf
```

## Notes

- Specifying a light that can be carried (e.g., torches) as akItem will always return false no matter if the light is equipped or not. To determine if the actor has a light equipped, use [[getequippeditemtype-actor|GetEquippedItemType()]]. Light forms will send [OnObjectEquipped()](/wiki/OnObjectEquipped_-_Actor) events, however.
- This function doesn't check the left hand when a character is dual wielding. See [Talk:IsEquipped - Actor‎](/wiki/Talk:IsEquipped_-_Actor) for an alternative.

## See Also

- [[actor-script|Actor Script]]
- [EquipItem - Actor](/wiki/EquipItem_-_Actor)

