---
id: locationhaskeyword
title: LocationHasKeyword
source_url: https://ck.uesp.net/wiki/LocationHasKeyword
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
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: location
  text: Location
- target_id: keyword
  text: Keyword
- target_id: haskeyword
  text: HasKeyword
- target_id: locationhasreftype
  text: LocationHasRefType
---

## Description

LocationHasKeyword returns 1 if the calling ref's current [[location|Location]] has the specified [[keyword|Keyword]].

Alternately, if used as a condition to fill a Location Alias on a quest, it will test the locations themselves for the specified keyword.

## Syntax

```
[ObjectREF.]LocationHasKeyword KeywordID
```

## Examples

```
AnoriathRef.LocationHasKeyword LocTypeDungeon   ;Returns 1 if Anoriath is in a dungeon.
```

## See Also

- [[haskeyword|HasKeyword]]
- [[locationhasreftype|LocationHasRefType]]

## Papyrus Version

[HasKeyword - Form](/wiki/HasKeyword_-_Form)

