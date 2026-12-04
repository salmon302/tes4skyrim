---
id: additem
title: AddItem
source_url: https://ck.uesp.net/wiki/AddItem
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Description
  anchor: '#description'
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Examples
  anchor: '#examples'
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Reference
  anchor: '#reference'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: removeitem
  text: RemoveItem
---

## Description

**AddItem** Adds Count items of object ObjectID to the calling container's inventory. It has two required parameters (the object to add and the quantity) and one optional parameter (whether to display a message on screen).

## Syntax

```
[ActorID|ContainerID.]AddItem ObjectID, Count, MessageHiddenFlag
```

## Examples

```
buddyref.additem FoodMead 11
```

Buddy now has 11 Meads

```
player.additem FoodMead 10
```

The player now has 10 Meads and message displays like normal

```
player.additem FoodMead 10 1
```

The player now has 10 Meads and no message would be displayed when these items are added

## Notes

- You can use a FormList as the item parameter - in this case, the function adds the count for each item in the list.

## See Also

- [[removeitem|RemoveItem]]
- [AddItemHealthPercent](/w/index.php?title=AddItemHealthPercent&action=edit&redlink=1)
- [AddToContainer](/wiki/AddToContainer)

## Reference

None provided.

## Papyrus Version

[ObjectReference.AddItem (Papyrus)](/wiki/ObjectReference.AddItem_(Papyrus))

