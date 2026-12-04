---
id: useweapon-procedure
title: UseWeapon (Procedure)
source_url: https://ck.uesp.net/wiki/UseWeapon_(Procedure)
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
- target_id: usemagic-procedure
  text: UseMagic (Procedure)
---

# Behavior

**Description:**
Actor will attack with a weapon -- swinging a sword, shooting a bow, etc.

- The actor will move to the specified Location.
- If the actor has a weapon of the specified Weapon type, in will then attack its Target, using the rules specified by the data.

**The procedure completes:**
If RepeatFire is false, will attack for the specified number of volleys, after which it will be considered to have completed successfully, if true, it will use weapon continously and never complete.

# Parameters

- **Location** (*[Location](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Specifies where to stand while attacking
- **Weapon** (*[TargetSelector](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Specifies a weapon type. In addition to types like "IronSword01," the Package Object dropdrown in the TargetSelector should also allow "Any melee," "Any missile" and possibly even "any weapon."
- **Target** (*[Target](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Specifies What to attack
- **AlwaysHit** (*[Bool](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** If true, shots will be treated as having hit the target, even if they hit something else. (For triggering OnHit script events, or doing damage, etc.)
- **RepeatFire** (*[Bool](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Actor will continue to fire as specified in Fire Rate. With this true, procedure has no "completed" state.
- **VolleyFire** (*[Bool](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Actor will fire volleys (randomly choosing volley size between Min and Max each time), with the specified pause (randomly choosing between min and max, in seconds). The alternative is simply to fire as rapidly as possible.
- **CrouchReload** (*[Bool](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Holdover from Fallout. Makes actors drop to a crouch before they reload their weapon. Probably will be deprecated in TESV.
- **DoNoDamage** (*[Bool](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Attacks may hit target, but will not deal any damage.
- **HoldWhenBlocked** (*[Bool](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Refrain from attacking if any other actor is either in our line of fire (within [fAIAimBlockedToleranceDegrees](/wiki/FAIAimBlockedToleranceDegrees)) or anywhere within a half-circle in front of us (of radius [fAIAimBlockedHalfCircleDistance](/wiki/FAIAimBlockedHalfCircleDistance)).
- **VolleyWaitMin** (*[Float](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Minimum time (in seconds) to wait between volleys (if using Volley fire).
- **VolleyWaitMax** (*[Float](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Maximum time (in seconds) to wait between volleys (if using Volley fire).
- **VolleysPerBurst** (*[Int](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** **FEATURE IN PROGRESS** This is currently mislabeled -- it should just be "VolleysToFire". If RepeatFire is false, we attack with this many volleys, and then the procedure is considered successfully complete. If RepeatFire is true this value is unused.
- **VolleyShotsMin** (*[Int](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Minimum number of shots to fire in one volley.
- **VolleyShotsMax** (*[Int](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Maximim number of shots to fire in one volley.
- **AllowCombatStart** (*[Bool](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** If true, starts normal combat when target is hit (or fired upon?).
- **AimWithoutFiring** (*[Bool](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** If true, aim but do not fire (thus ignoring many of the other parameters' values)
- **AlwaysPowerAttack** (*[Bool](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** If true, only use power attacks.
- **DoHeadTracking** (*[Bool](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** ???
- **BlockPercent** (*[Float](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** ??? (assuming this mimics the blocking [Combat Style](/wiki/Combat_Style) setting?)

# Notes

- Does this procedure have a defined ending?
  - Yes, but only if RepeatFire is false. The procedure will attack for the specified number of volleys, after which it will be considered to have completed successfully.
- How does this procedure deal with multiple targets?
  - If an ObjectList is passed into the Target parameter, only the first target in an ObjectList is considered.

# See Also

- [Shout (Procedure)](/wiki/Shout_(Procedure))
- [UseMagic (Procedure)](/wiki/UseMagic_(Procedure))

