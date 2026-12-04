---
id: hasequippedspell
title: HasEquippedSpell
source_url: https://ck.uesp.net/wiki/HasEquippedSpell
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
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
- target_id: casting-source
  text: Casting Source
---

HasEquippedSpell or HasSpell will indicate whether or not the reference actor has a spell equipped at a particular [[casting-source|Casting Source]].

**Syntax**

```
[actor].HasSpell SpellID Source
```

**Example**

```
player.HasSpell flames Right
```

This'll return 1.0 if the actor currently has the spell SpellID equipped at the "Right" Casting Source.

## Notes

HasEquippedSpell is currently broken as a condition function. There is no selectable parameter for the Spell ID. Instead consider trying to combine spellhaskeyword and spellhascastingperk in a way where only the desired spell is likely to be described, or adding a unique keyword to the spells you wish to detect.

## *See Also*

[EquipSpell](/wiki/EquipSpell)

## Papyrus Version

[GetEquippedSpell - Actor](/wiki/GetEquippedSpell_-_Actor)

