---
id: isbribedbyplayer
title: IsBribedbyPlayer
source_url: https://ck.uesp.net/wiki/IsBribedbyPlayer
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: isintimidatedbyplayer
  text: IsIntimidatedbyPlayer
---

This function returns 1 if it's run on an actor who [has been bribed by the player](/wiki/SetBribed_-_Actor), or 0 otherwise.

The function works by checking an internal datestamp which indicates when the actor was marked as bribed, comparing that datestamp to the current date. Tampering with the current date (i.e. by modifying the values of [globals](/wiki/Global) like GameYear) and rewinding to before an actor was bribed may cause this condition to no longer recognize them as bribed. (Using [Actor.SetBribed](/wiki/SetBribed_-_Actor) would be a saner way to clear the "bribed" flag.)

## See Also

- [[isintimidatedbyplayer|IsIntimidatedbyPlayer]]

