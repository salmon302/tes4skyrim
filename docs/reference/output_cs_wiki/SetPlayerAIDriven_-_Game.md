---
id: setplayeraidriven-game
title: SetPlayerAIDriven - Game
source_url: https://ck.uesp.net/wiki/SetPlayerAIDriven_-_Game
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
outbound_links: []
---

**Member of:** [Game Script](/wiki/Game_Script)

Set the state of the player as AI driven to allow for the player run packages

## Syntax

```
Function SetPlayerAIDriven(bool abAIDriven = true) native global
```

## Parameters

- abAIDriven: Specifies whether to turn the AI flag on or off
  - **Default**: True

## Return Value

None

## Examples

```
; Turn on the AI driven flag
Game.SetPlayerAIDriven()
```

```
; Turn off the AI driven flag
Game.SetPlayerAIDriven(false)
```

## See Also

- [Game Script](/wiki/Game_Script)

