---
id: usemagic-procedure
title: UseMagic (Procedure)
source_url: https://ck.uesp.net/wiki/UseMagic_(Procedure)
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 1
  title: Behavior
  anchor: '#behavior'
- level: 1
  title: Parameters
  anchor: '#parameters'
- level: 1
  title: Notes
  anchor: '#notes'
- level: 1
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: useweapon-procedure
  text: UseWeapon (Procedure)
---

# Behavior

**Description:**
Actor walks to location and casts spell at target.

**The procedure completes:**
When spell is cast, and num to CastMin/Max is reached.

# Parameters

- **Location** (*[Location](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Actor will walk to this location before casting spell.
- **Spell** (*[TargetSelector](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Spell to cast.
- **HoldWhenBlocked** (*[Bool](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** If true, and an actor other than the target is in the way, do not cast the spell.
- **CastTimeMin** (*[Float](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** The minimum amount of time the actor will play the casting animation.
- **CastTimeMax** (*[Float](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** The maximum amount of time the actor will play the casting animation.
- **CoolDownTimeMin** (*[Float](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** The minimum time between casts.
- **CoolDownTimeMax** (*[Float](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** The maximum time between casts.
- **DualCast** (*[Bool](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** If true, will dual cast the spell.

# Notes

- If a specific spell is assigned by Object ID, an actor will attempt to cast the spell even if it is not in his/her spell list.
- If a range of spell is assigned (eg Spells: Range Self), an actor will only attempt to cast a spell if such spells are in his/her spell list. Alias spells are not considered.
  - If the actor has no spells that qualify, he/she will draw his/her weapon and remain in an alert pose.
- Unlike when using the [Cast](/wiki/Cast_-_Spell) function, the actor will play the casting animations. However, magicka is still not depleted.
  - If the actor does not have enough magicka to cast the spell, he/she will remain in an alert pose with the spell equipped until he/she has enough magicka to finish casting the spell.

# See Also

- [Shout (Procedure)](/wiki/Shout_(Procedure))
- [UseWeapon (Procedure)](/wiki/UseWeapon_(Procedure))

