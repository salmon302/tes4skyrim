---
id: getrealhourspassed-game
title: GetRealHoursPassed - Game
source_url: https://ck.uesp.net/wiki/GetRealHoursPassed_-_Game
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
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links: []
---

**Member of:** [Game Script](/wiki/Game_Script)

Returns the number of real-life hours the player has been playing.

## Syntax

```
float Function GetRealHoursPassed() native global
```

## Parameters

None.

## Return Value

The number of real-life hours the player has been playing.

## Examples

```
Debug.Trace("You've been playing for " + Game.GetRealHoursPassed() + " hours!")
```

## Notes

- Return value is the total real-life hours the player has been playing since the creation of the character. If your save file says 400 hours, that's what this function will return.

## See Also

- [Game Script](/wiki/Game_Script)
- [GameTimeToString - Utility](/wiki/GameTimeToString_-_Utility)
- [GetCurrentGameTime - Utility](/wiki/GetCurrentGameTime_-_Utility)
- [Wait - Utility](/wiki/Wait_-_Utility)

