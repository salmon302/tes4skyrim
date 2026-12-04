---
id: enableplayercontrols
title: EnablePlayerControls
source_url: https://ck.uesp.net/wiki/EnablePlayerControls
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Description
  anchor: '#description'
- level: 2
  title: Syntax
  anchor: '#syntax'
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
- target_id: disableplayercontrols
  text: DisablePlayerControls
- target_id: getplayercontrolsdisabled
  text: GetPlayerControlsDisabled
---

## Description

**EnablePlayerControls** enables the player's controls after use of [[disableplayercontrols|DisablePlayerControls]].

## Syntax

```
EnablePlayerControls([MovementFlag][, FightingFlag][, POVFlag][, LookingFlag][, SneakingFlag][, MenuFlag][, ActivateFlag])
```

Where each Flag is a boolean value (either 0 or False, either 1 or True). Default (no parameters) is equivalent to:

```
EnablePlayerControls(1, 1, 1, 1, 1, 1, 1)
```

## Examples

```
EnablePlayerControls()
```

Player's controls are completely enabled

```
EnablePlayerControls(1, 1, 0)
```

Turns back on ability to move and fighting, but not to POV, Looking... (assuming they were currently disabled)

## Notes

- See [[disableplayercontrols|DisablePlayerControls]] for flag definitions.

## See Also

[[disableplayercontrols|DisablePlayerControls]]
[[getplayercontrolsdisabled|GetPlayerControlsDisabled]]

## Papyrus Version

[EnablePlayerControls - Game](/wiki/EnablePlayerControls_-_Game)

