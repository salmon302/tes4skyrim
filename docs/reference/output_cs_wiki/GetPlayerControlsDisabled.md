---
id: getplayercontrolsdisabled
title: GetPlayerControlsDisabled
source_url: https://ck.uesp.net/wiki/GetPlayerControlsDisabled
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
outbound_links:
- target_id: enableplayercontrols
  text: EnablePlayerControls
- target_id: disableplayercontrols
  text: DisablePlayerControls
---

## Description

**GetPlayerControlsDisabled** returns a list of values for the following:

- Movement
- Fighting
- POV Switch
- Looking
- Sneaking
- Menu
- Activate
- PlayerControls::bDisablePOVChange[Script]
- PlayerControls::bDisablePOVChange[Werewolf]
- PlayerControls::bActivationDisabled
- JournalMenu::bTabsDisabled

## Syntax

```
GetPlayerControlsDisabled
```

## Examples

```
GetPlayerControlsDisabled 1 0 0 0 0 0 0 0 0 0
```

Returns 1 if player's Movement is currently disabled.

## Notes

- Default (no parameters) is equivalent to:```
  GetPlayerControlsDisabled 1 1 1 1 1 1 1  ; Return true if any controls are currently disabled.
  ```

  The function returns true if ANY of the specified controls are currently disabled (see examples).
- Attempting to use this as a condition function in the Skyrim LE Creation Kit will trigger an assertion failure (though the Creation Kit will not crash if you click "Retry"). The condition is programmed as having eight parameters, and the Creation Kit's UI supports no more than three. It is not known whether the Creation Kit can actually save this condition, or whether the resulting data would load properly.

## See Also

[[enableplayercontrols|EnablePlayerControls]]
[[disableplayercontrols|DisablePlayerControls]]

