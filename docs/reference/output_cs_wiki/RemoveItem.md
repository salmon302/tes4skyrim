---
id: removeitem
title: RemoveItem
source_url: https://ck.uesp.net/wiki/RemoveItem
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
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: additem
  text: AddItem
- target_id: getitemcount
  text: GetItemCount
---

## Description

**RemoveItem** Removes *Count* items of object *ObjectID* from the calling container's inventory. It has two required parameters (the object to remove and the quantity).

## Syntax

```
[ActorID|ContainerID.]RemoveItem ObjectID, Count, MessageHiddenFlag
```

## Examples

```
buddyref.RemoveItem Lockpick 11
```

Buddy loses 11 lockpicks

## Notes

- You can use a FormList as the item parameter - in this case, the function removes the count for each item in the list.

## See Also

[[additem|AddItem]]
[[getitemcount|GetItemCount]]
[RemoveAllItems](/wiki/RemoveAllItems)

## Papyrus Version

[ObjectReference.RemoveItem (Papyrus)](/wiki/ObjectReference.RemoveItem_(Papyrus))

