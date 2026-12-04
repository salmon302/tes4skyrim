---
id: getincurrentloc
title: GetInCurrentLoc
source_url: https://ck.uesp.net/wiki/GetInCurrentLoc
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
  title: Papyrus Functions
  anchor: '#papyrus-functions'
outbound_links:
- target_id: reference
  text: persistence location
- target_id: location
  text: Location
- target_id: getincurrentlocalias
  text: GetInCurrentLocAlias
- target_id: getcurrentlocation-objectreference
  text: GetCurrentLocation - ObjectReference
- target_id: ischild-location
  text: IsChild - Location
---

## Description

GetInCurrentLoc returns 1 if the reference's current location is (or has a parent location of) the supplied location. If run on a location, returns 1 if the parent of the location is (or has a parent location of) the supplied location.

When you use `GetInCurrentLoc` to fill a [Reference Alias](/wiki/Reference_Alias), be aware that a reference's current *actual* location as well as its [[reference#Persist_Location|*persistence location*]], if it has one, will be considered.

For example, if an Actor is currently in Markarth but has a persistence location of `WhiterunLocation`, then `GetInCurrentLoc WhiterunLocation` will match the Actor, even though the Actor is actually in Markarth.

## Syntax

```
[ObjectREF].GetInCurrentLoc Location
```

## Examples

```
player.GetInCurrentLoc WhiterunLocation   ;returns true if player is in WhiterunLocation or in a location that has WhiterunLocation as a parent.
```

## See Also

- [[location|Location]]
- [[getincurrentlocalias|GetInCurrentLocAlias]]

## Papyrus Functions

- [[getcurrentlocation-objectreference|GetCurrentLocation - ObjectReference]]
- [[ischild-location|IsChild - Location]]

