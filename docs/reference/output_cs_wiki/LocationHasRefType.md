---
id: locationhasreftype
title: LocationHasRefType
source_url: https://ck.uesp.net/wiki/LocationHasRefType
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
- target_id: locationhaskeyword
  text: LocationHasKeyword
---

## Description

LocationHasRefType returns 1 if the calling ref's current Location has the specified Location Ref Type.

Alternately, if used as a condition to fill a Location Alias on a quest, it will test the locations themselves for the specified ref types.

## Syntax

```
[ObjectREF.]LocationHasRefType LocationRefTypeID
```

## Examples

```
AnoriathREF.LocationHasRefType Boss  ;Returns 1 if AnoriathREF's current location has a boss.
```

## See Also

- [[locationhaskeyword|LocationHasKeyword]]

## Papyrus Version

[HasRefType - Location](/wiki/HasRefType_-_Location)

