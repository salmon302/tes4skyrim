---
id: getkeyworditemcount
title: GetKeywordItemCount
source_url: https://ck.uesp.net/wiki/GetKeywordItemCount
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
- target_id: getitemcount
  text: GetItemCount
---

## Description

Returns the number of items in the actor's inventory with the specified keyword on them. It also works for containers.

## Syntax:

```
GetKeywordItemCount KeywordID
```

## Examples:

```
GetKeywordItemCount 000917e7 (VendorItemArrow)  ;returns the number of items in the actor's inventory that have the VendorItemArrow keyword
```

## See Also

[[additem|AddItem]]
[[removeitem|RemoveItem]]
[[getitemcount|GetItemCount]]

## Papyrus Version

[ObjectReference.GetItemCount (Papyrus)](/wiki/ObjectReference.GetItemCount_(Papyrus))

