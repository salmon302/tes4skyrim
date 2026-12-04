---
id: hasmagiceffectkeyword
title: HasMagicEffectKeyword
source_url: https://ck.uesp.net/wiki/HasMagicEffectKeyword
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
  title: Example
  anchor: '#example'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: spell
  text: Spell
- target_id: magic-effect
  text: Magic Effect
- target_id: keyword
  text: Keyword
- target_id: hasmagiceffect
  text: HasMagicEffect
- target_id: isspelltarget
  text: IsSpellTarget
---

## Description

If the calling reference is being affected by a [[spell|Spell]] that *[can potentially apply](/wiki/Effect_List)* a [[magic-effect|Magic Effect]] with the specified [[keyword|Keyword]], then the condition function returns 1. This means that a magic effect will cause this function to return 1 if the effect-side conditions are met, even if the spell-side conditions aren't met and the effect isn't actually active.

In other words, "having a magic effect" is distinct from "being affected by a magic effect," and this function tests for the former.

## Syntax

```
ActorRef.HasMagicEffectKeyword KeywordString
```

## Example

```
Player.HasMagicEffectKeyword "MagicBlessing"
```

## Papyrus Version

[Actor.HasMagicEffectWithKeyword](/wiki/HasMagicEffectWithKeyword_-_Actor)

## See Also

[[hasmagiceffect|HasMagicEffect]]
[[isspelltarget|IsSpellTarget]]
[OnMagicEffectHit](/w/index.php?title=OnMagicEffectHit&action=edit&redlink=1)

