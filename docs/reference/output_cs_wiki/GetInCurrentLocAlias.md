---
id: getincurrentlocalias
title: GetInCurrentLocAlias
source_url: https://ck.uesp.net/wiki/GetInCurrentLocAlias
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: location
  text: Location
- target_id: reference
  text: persistence location
- target_id: getincurrentloc
  text: GetInCurrentLoc
- target_id: getcurrentlocation-objectreference
  text: GetCurrentLocation - ObjectReference
- target_id: ischild-location
  text: IsChild - Location
---

GetInCurrentLocAlias returns TRUE if the reference's current [[location|Location]] is (or has a parent location of) the supplied [alias](/wiki/Location_Alias). If run on a location, returns TRUE if the parent of the location is (or has a parent location of) the supplied alias.

When you use `GetInCurrentLocAlias` to fill a [Reference Alias](/wiki/Reference_Alias), be aware that a reference's current *actual* location as well as its [[reference#Persist_Location|*persistence location*]], if it has one, will be considered.

For example, if you have a Location Alias named `WhiterunAlias` that is filled with `WhiterunLocation`, and if an Actor is currently in Markarth but has a persistence location of `WhiterunLocation`, then `GetInCurrentLocAlias WhiterunAlias` will match the Actor, even though the Actor is actually in Markarth.

## See Also

- [[location|Location]]
- [[getincurrentloc|GetInCurrentLoc]]

## Papyrus Version

[[getcurrentlocation-objectreference|GetCurrentLocation - ObjectReference]]
[[ischild-location|IsChild - Location]]

