---
id: spellhaskeyword
title: SpellHasKeyword
source_url: https://ck.uesp.net/wiki/SpellHasKeyword
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: casting-source
  text: Casting Source
- target_id: keyword
  text: Keyword
- target_id: getcurrentcastingtype
  text: GetCurrentCastingType
- target_id: haskeyword
  text: HasKeyword
---

**Syntax**

```
[actor].SpellHasKeyword Source KeywordID
```

**Example**

```
player.SpellHasKeyword Left MagicDamageFire
```

SpellHasKeyword will indicate whether or not the spell equipped at the actor's specified [[casting-source|Casting Source]] has the given [[keyword|Keyword]].

## *See Also*

[[getcurrentcastingtype|GetCurrentCastingType]]

[[haskeyword|HasKeyword]]

