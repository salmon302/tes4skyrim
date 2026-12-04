---
id: location
title: Location
source_url: https://ck.uesp.net/wiki/Location
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 1
  title: Location Object
  anchor: '#location-object'
- level: 1
  title: Location Dialog
  anchor: '#location-dialog'
- level: 2
  title: ID
  anchor: '#id'
- level: 2
  title: Name
  anchor: '#name'
- level: 2
  title: Parent Location
  anchor: '#parent-location'
- level: 2
  title: World Location Marker Ref
  anchor: '#world-location-marker-ref'
- level: 2
  title: World Location Radius
  anchor: '#world-location-radius'
- level: 2
  title: Horse Marker Ref
  anchor: '#horse-marker-ref'
- level: 2
  title: Music
  anchor: '#music'
- level: 2
  title: Unreported Crime Faction
  anchor: '#unreported-crime-faction'
- level: 2
  title: Keywords
  anchor: '#keywords'
- level: 2
  title: Location Ref Types
  anchor: '#location-ref-types'
- level: 2
  title: Cells
  anchor: '#cells'
- level: 2
  title: Actors
  anchor: '#actors'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: object-window
  text: Object Window
- target_id: render-window
  text: Render Window
---

# Location Object

**Location** objects are found in the [[object-window|Object Window]] under [WorldData](/wiki/Category:WorldData).

To create a new Location, right-click in the list of Locations in the [[object-window|Object Window]] and select "new" from the popup. To create a new location based off an existing location, right-click the location you wish to use as a basis and select "duplicate". To delete an existing location, right-click that location and select delete.

# Location Dialog

[![Jb Location01a.jpg](/w/images/6/68/Jb_Location01a.jpg)](/wiki/File:Jb_Location01a.jpg)

## ID

Editor ID of Location object.

## Name

Name of the Location.

## Parent Location

Use the drop down to choose a location to be used as the Parent Location.

## World Location Marker Ref

Usually, the map marker of the location is used.

## World Location Radius

Usually kept at the default of 0 (zero).

## Horse Marker Ref

Press the "Select Horse Marker" to select the Horse Marker for the location.

## Music

## Unreported Crime Faction

## Keywords

Add or create a new keyword that will be associated with this location by right-clicking in the list and choosing Add or New. In the above example (BleakcoastCaveLocation), the keywords associated with the location are LocSetCave, LocTypeAnimalDen, LocTypeDungeon, LocTypeClearable, LocSetCaveIce.

## Location Ref Types

Lists the [Location Ref Types](/wiki/Location_Ref_Type) associated with the location. Double-clicking on any of the loc ref types will load up the cell in the [[render-window|Render Window]] and select the reference that has that location ref type.

## Cells

Lists the cells that are tagged with this location. Double-clicking on the IDs in the list will load up that cell in the [[render-window|Render Window]].

## Actors

Lists the actors that are tagged with this location. Double-clicking on the IDs in the list will load up that cell and select that actor in the [[render-window|Render Window]].

## See Also

[Location Hierarchy](/wiki/Location_Hierarchy)

