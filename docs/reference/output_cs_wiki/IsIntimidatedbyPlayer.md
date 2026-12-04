---
id: isintimidatedbyplayer
title: IsIntimidatedbyPlayer
source_url: https://ck.uesp.net/wiki/IsIntimidatedbyPlayer
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: isbribedbyplayer
  text: IsBribedbyPlayer
---

This function returns 1 if it's run on an actor who [has been intimidated by the player](/wiki/SetIntimidated_-_Actor), or 0 otherwise.

The function works by checking an internal datestamp which indicates when the actor was marked as intimidated, comparing that datestamp to the current date. Tampering with the current date (i.e. by modifying the values of [globals](/wiki/Global) like GameYear) and rewinding to before an actor was intimidated may cause this condition to no longer recognize them as intimidated. (Using [Actor.SetIntimidated](/wiki/SetIntimidated_-_Actor) would be a saner way to clear the "intimidated" flag.)

## See Also

- [[isbribedbyplayer|IsBribedbyPlayer]]

