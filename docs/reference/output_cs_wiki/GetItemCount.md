---
id: getitemcount
title: GetItemCount
source_url: https://ck.uesp.net/wiki/GetItemCount
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Description
  anchor: '#description'
- level: 2
  title: 'Syntax:'
  anchor: '#syntax'
- level: 2
  title: 'Examples:'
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
- target_id: removeitem
  text: RemoveItem
---

## Description

Returns the number of ObjectID in the actor's inventory. It also works for containers.

## Syntax:

```
GetItemCount ObjectID
```

## Examples:

```
GetItemCount 0001397D (Iron Arrow)  ;returns the number of Iron Arrows the Actor currently has
```

## Notes

- You can use a reference variable as ObjectID.
- You can use a FormList as the item parameter -- in this case, the function returns the sum of the counts for all items in the list.

## See Also

[[additem|AddItem]]
[[removeitem|RemoveItem]]

## Papyrus Version

[ObjectReference.GetItemCount (Papyrus)](/wiki/ObjectReference.GetItemCount_(Papyrus))

