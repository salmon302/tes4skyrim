---
id: istalking
title: IsTalking
source_url: https://ck.uesp.net/wiki/IsTalking
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Return Value
  anchor: '#return-value'
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: issceneplaying
  text: IsScenePlaying
- target_id: isinscene
  text: IsInScene
- target_id: isindialoguewithplayer-objectreference
  text: IsInDialogueWithPlayer
- target_id: isgreetingplayer
  text: IsGreetingPlayer
- target_id: istalkingactivatoractor
  text: IsTalkingActivatorActor
---

## Syntax

```
<ActorRef>.IsTalking
```

## Return Value

1 if the actor is currently talking.

## Notes

- This appears to work only for dialogue, not for scenes. For these, [[issceneplaying|IsScenePlaying]] and [[isinscene|IsInScene]] may be more useful.
- IsTalking appears to have no effect when used as a condition to check if the player is in dialogue.
- It is unclear whether this returns true if they are in dialog with the player, like [[isindialoguewithplayer-objectreference|IsInDialogueWithPlayer]], or only if they are currently speaking. Use with caution in these cases, and document your findings on this page.

## See Also

- [[isgreetingplayer|IsGreetingPlayer]]
- [[istalkingactivatoractor|IsTalkingActivatorActor]]
- [[isindialoguewithplayer-objectreference|IsInDialogueWithPlayer - ObjectReference]]

