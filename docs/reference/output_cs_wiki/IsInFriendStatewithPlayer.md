---
id: isinfriendstatewithplayer
title: IsInFriendStatewithPlayer
source_url: https://ck.uesp.net/wiki/IsInFriendStatewithPlayer
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links:
- target_id: isbribedbyplayer
  text: IsBribedbyPlayer
- target_id: isintimidatedbyplayer
  text: IsIntimidatedbyPlayer
---

This function returns 1 if it's run on an actor and if any of the following are true; it returns 0 otherwise.

- Running [[isbribedbyplayer|IsBribedbyPlayer]] on this actor would return 1.
- Running [[isintimidatedbyplayer|IsIntimidatedbyPlayer]] on this actor would return 1.
- The actor's relationship level with the player is greater than or equal to the *iRelationshipFriendValue* game setting.

