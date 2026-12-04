---
id: getheadingangle
title: GetHeadingAngle
source_url: https://ck.uesp.net/wiki/GetHeadingAngle
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: getheadingangle-objectreference
  text: GetHeadingAngle - ObjectReference
---

**Syntax:**

```
GetHeadingAngle ObjectRefID
```

**Example:**

```
GetHeadingAngle StrangeStatue
```

Returns the angle between the caller's heading and the ObjectRefID in a range from -180 to 180.

For example, say the player is facing due north. The object StrangeStatue is due west of the player. The command:

```
  player.GetHeadingAngle StrangeStatue
```

would return -90.

When you add this value to the player's current heading angle, he will face the statue:

```
  set angle to player.getangle z + player.GetHeadingAngle StrangeStatue
  player.setangle z angle

```

## Notes

This function seems to be broken when checking Player Heading-Angle relative to a Given Reference, however the reverse does work as expected (checking Given Reference Heading-Angle relative to the Player). See [talk](/wiki/Talk:GetHeadingAngle) page for more info.

## Papyrus Version

[[getheadingangle-objectreference|GetHeadingAngle - ObjectReference]]

