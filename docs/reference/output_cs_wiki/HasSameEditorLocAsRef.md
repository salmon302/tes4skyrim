---
id: hassameeditorlocasref
title: HasSameEditorLocAsRef
source_url: https://ck.uesp.net/wiki/HasSameEditorLocAsRef
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 1
  title: Description
  anchor: '#description'
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Examples
  anchor: '#examples'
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
- target_id: location
  text: Location
- target_id: keyword
  text: Keyword
- target_id: hassameeditorlocasrefalias
  text: HasSameEditorLocAsRefAlias
- target_id: isinsamecurrentlocasref
  text: IsInSameCurrentLocAsRef
- target_id: geteditorlocation-objectreference
  text: GetEditorLocation - ObjectReference
---

# Description

HasSameEditorLocAsRef returns 1 if the two refs' Editor Locations are the same [[location|Location]], or their editor locations have a parent location matching the (optional) [[keyword|Keyword]].

The keyword is used to essentially define which "level" of location to test. For example, if two actors' editor locations are each a different interior (their houses), and each of the their houses are attached to locations that have the same parent location (a town), then passing a keyword associated with that parent location (such as LocTypeTown), it will return true.

Not passing the keyword tests against the immediate location of the cell each reference is placed in the render window of the editor (in other words, it doesn't care if they share any of same parent locations).

Usually you will be supplying a keyword that helps define the "range" of the location you are looking at, above the particular immediate location the reference is placed. For example, are these two references in the same dungeon, or town, or Hold, rather than are these two reference in the same house, or room.

*Note: When used as a condition when filling Location Alias, it will be filled with a location having the keyword type and that is (or is the parent location of) the parameter reference's editor location.*

## Syntax

```
[ObjectREF.]HasSameEditorLocAsRef OtherRef LocationKeyword
```

## Examples

```
player.HasSameEditorLocAsRef AlvorRef     ; returns true if both player and AlvorRef have the same editor location
```

```
player.HasSameEditorLocAsRef AlvorRef LocTypeCity      ; returns true if both player and AlvorRef have editor locations in a cell in a location that has the keyword LocTypeCity (or has the same parent location which does).
```

## See Also

- [[location|Location]]
- [[hassameeditorlocasrefalias|HasSameEditorLocAsRefAlias]]
- [[isinsamecurrentlocasref|IsInSameCurrentLocAsRef]]

## Reference

- [How to Fill a location alias with a child location](/wiki/How_to_Fill_a_location_alias_with_a_child_location)

## Papyrus Version

[[geteditorlocation-objectreference|GetEditorLocation - ObjectReference]]
[HasCommonParent - Location](/wiki/HasCommonParent_-_Location)

