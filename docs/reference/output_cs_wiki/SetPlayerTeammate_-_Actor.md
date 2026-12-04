---
id: setplayerteammate-actor
title: SetPlayerTeammate - Actor
source_url: https://ck.uesp.net/wiki/SetPlayerTeammate_-_Actor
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
- target_id: actor-script
  text: Actor Script
---

**Member of:** [[actor-script|Actor Script]]

Flags this actor as a teammate of the player or not. Once an NPC becomes a teammate, the following becomes true:

1. NPC will sneak if the player sneaks, stop sneaking if the player stops sneaking.
2. NPC will draw a weapon if the player draws a weapon.
3. NPC will equip their best armor (instead of wearing their default Outfit)
4. Crimes committed by the NPC are considered crimes the player has committed.
5. (Optional) NPC can be issued commands.

## Syntax

```
Function SetPlayerTeammate(bool abTeammate = true, bool abCanDoFavor = true) native
```

## Parameters

- abTeammate: Whether to set or clear the actor's teammate status.
  - **Default**: True
- abCanDoFavor: Whether to set or clear the actor's ability to do favors when they are the player's teammate.
  - **Default**: True

## Return Value

None.

## Examples

```
; Set Buddy as a teammate
Buddy.SetPlayerTeammate()
```

```
; Clear buddy's teammate status
Buddy.SetPlayerTeammate(false)
```

## See Also

- [IsPlayerTeammate - Actor](/wiki/IsPlayerTeammate_-_Actor)
- [[actor-script|Actor Script]]

