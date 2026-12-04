---
id: isindialoguewithplayer-objectreference
title: IsInDialogueWithPlayer - ObjectReference
source_url: https://ck.uesp.net/wiki/IsInDialogueWithPlayer_-_ObjectReference
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Parameters
  anchor: '#parameters'
- level: 2
  title: Return Value
  anchor: '#return-value'
- level: 2
  title: Examples
  anchor: '#examples'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: isgreetingplayer
  text: IsGreetingPlayer
- target_id: istalking
  text: IsTalking
- target_id: istalkingactivatoractor
  text: IsTalkingActivatorActor
---

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Is this actor or talking activator currently talking to the player?

## Syntax

```
bool Function IsInDialogueWithPlayer() native
```

## Parameters

None.

## Return Value

Whether this actor or talking activator is currently talking to the player or not. If not an actor or talking activator, will always return false.

## Examples

```
; Is chatterbox talking to the player?
ObjectReference Chatterbox = Alias_Chatterbox.GetReference()
bool chatterboxIsTalking = Chatterbox.IsInDialogueWithPlayer()
```

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [[isgreetingplayer|IsGreetingPlayer]]
- [[istalking|IsTalking]]
- [[istalkingactivatoractor|IsTalkingActivatorActor]]

