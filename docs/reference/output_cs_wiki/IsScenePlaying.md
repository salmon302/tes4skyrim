---
id: issceneplaying
title: IsScenePlaying
source_url: https://ck.uesp.net/wiki/IsScenePlaying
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
  title: Reference
  anchor: '#reference'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links: []
---

## Description

**IsScenePlaying** Returns 1 if the specified scene is currently playing.

## Syntax

```
IsScenePlaying SceneID
```

## Examples

```
IsScenePlaying SceneA
```

Returns true if SceneA is currently playing.

## Notes

- As with its papyrus counterpart, this has a possibility to return true, even if the scene is NOT playing. [Source](http://forums.bethsoft.com/topic/1488175-trouble-starting-a-scene/#entry23342728)

## See Also

[StartScene](/wiki/StartScene)
[StopScene](/wiki/StopScene)

## Reference

None provided.

## Papyrus Version

[Scene.IsPlaying (Papyrus)](/wiki/Scene.IsPlaying_(Papyrus))

