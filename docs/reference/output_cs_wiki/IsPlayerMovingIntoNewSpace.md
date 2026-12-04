---
id: isplayermovingintonewspace
title: IsPlayerMovingIntoNewSpace
source_url: https://ck.uesp.net/wiki/IsPlayerMovingIntoNewSpace
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Notes
  anchor: '#notes'
outbound_links: []
---

Returns 1 if the player is in the process of moving into a new space, i.e. fast traveling or moving through a load door.

## Notes

- This condition will only return 1 while the player is **in** the loading screen, giving 0 as a result before and after the process. Only condition checks that run even while loading zones will be able to make use of this condition.

- For example, this condition will be checked in [Packages](/wiki/Packages) and [Procedures](/wiki/Procedures). The actor will change behavior accordingly (for example, to avoid loading into the new zone before the player does), and then re-evaluate packages. Other condition checks seem to be ignored, such as in magic effects or spells, as they probably don't run condition checks while loading.

- It's possible to make use of this in combination with [Package Fragments](/wiki/Package_Fragments) (specifically on package change) to trigger scripts when the player is loading screens.

