---
id: disableplayercontrols
title: DisablePlayerControls
source_url: https://ck.uesp.net/wiki/DisablePlayerControls
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 3
  title: Flag Definitions
  anchor: '#flag-definitions'
- level: 2
  title: Examples
  anchor: '#examples'
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: enableplayercontrols
  text: EnablePlayerControls
- target_id: getplayercontrolsdisabled
  text: GetPlayerControlsDisabled
---

**DisablePlayerControls** disables some or all of the player's controls.

## Syntax

```
DisablePlayerControls([MovementFlag][, FightingFlag][, POVFlag][, LookingFlag][, SneakingFlag][, MenuFlag][, ActivateFlag])
```

Where each Flag is a boolean value (either 0 or False, either 1 or True). Default (empty parenthesis) is equivalent to:

```
DisablePlayerControls(1, 1, 0, 0, 0, 1, 1)  ; POV, Looking, and Sneaking are still enabled
```

1 = Disabled - Will Disable the Flag.

0 = Enabled - Will keep the Flag enabled, so the player can use the Flag.

### Flag Definitions

MovementFlag
:   Player movement is disabled. Activation of world objects is disabled. HUD is partially disabled: Action Points, Health, Crosshair.

FightingFlag
:   Player cannot bring up a weapon. If the player currently has a weapon out, the weapon will be holstered.

POVFlag
:   Player cannot go into 3rd person view. If currently in 3rd person, the view is forced into first person.

LookingFlag
:   Player looking is disabled -- the player's view is locked into its current position.

SneakingFlag
:   Player cannot go into sneak mode. If currently sneaking, forces you out of sneak mode.

MenuFlag
:   Player cannot use the four main menus.

ActivateFlag
:   Player cannot activate anything.

## Examples

```
DisablePlayerControls
```

Player's controls are disabled, except for Looking.

```
DisablePlayerControls 0 0 1 0 0
```

Player's ability to equip or use a weapon is disabled; all other controls are unaffected.

## Notes

## See Also

[[enableplayercontrols|EnablePlayerControls]]
[[getplayercontrolsdisabled|GetPlayerControlsDisabled]]

## Papyrus Version

[DisablePlayerControls - Game](/wiki/DisablePlayerControls_-_Game)

