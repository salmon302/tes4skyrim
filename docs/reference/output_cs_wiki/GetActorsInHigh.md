---
id: getactorsinhigh
title: GetActorsInHigh
source_url: https://ck.uesp.net/wiki/GetActorsInHigh
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Example
  anchor: '#example'
- level: 2
  title: Notes
  anchor: '#notes'
outbound_links: []
---

Returns the number of actors in "high" memory. These are actors that are close enough to the player to play animations, evaluate and run AI packages, and so on. Actors are swapped in and out of high memory as the player moves about the game world. As an example, this function could be used to prevent the execution of computationally or graphically expensive actions (scripts, spawning additional actors, and so on) when more than a certain number of actors are in high memory in order to maintain performance.

As of Skyrim 1.8.151, this condition function is not used in Skyrim or any of its [official plug-ins](http://www.uesp.net/wiki/Skyrim:Official_Plug-ins).

## Example

This function would return true if the number of actors in high memory were less than 20.

[![Chesko confunc GetActorsInHigh.jpg](/w/images/f/fb/Chesko_confunc_GetActorsInHigh.jpg)](/wiki/File:Chesko_confunc_GetActorsInHigh.jpg)

## Notes

- The player is **not** counted when evaluating GetActorsInHigh. For example, evaluating GetActorsInHigh when the player is in an interior cell with no other actors will return 0.
- Dead actors are counted when evaluating GetActorsInHigh.

