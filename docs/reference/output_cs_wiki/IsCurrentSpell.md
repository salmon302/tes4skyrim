---
id: iscurrentspell
title: IsCurrentSpell
source_url: https://ck.uesp.net/wiki/IsCurrentSpell
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 3
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: casting-source
  text: Casting Source
- target_id: getcurrentcastingtype
  text: GetCurrentCastingType
---

IsCurrentSpell will indicate whether or not the specified spell is equipped at the actor's specified [[casting-source|Casting Source]].

**Syntax**

```
actorRef.IsCurrentSpell SpellID Source
```

**Example**

```
player.IsCurrentSpell Healing Left
```

### Notes

Cursory testing seems to indicate that this condition is not working properly. (See talk page for details: [Talk:IsCurrentSpell](/wiki/Talk:IsCurrentSpell) )

## *See Also*

[[getcurrentcastingtype|GetCurrentCastingType]]

