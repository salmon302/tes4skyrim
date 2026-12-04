---
id: guard-procedure
title: Guard (Procedure)
source_url: https://ck.uesp.net/wiki/Guard_(Procedure)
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
outbound_links: []
---

# Behavior

**Description:**
Actor will draw weapon and say tresspassing dialogue, after a few warnings will attack. (It will not cause the actor to pursue the warned actor [usually player] if combat does not start)

**The procedure completes:**
???

# Parameters

- **RestrictedArea** (*[Location](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Location that the actor is guarding
- **SuspiciousOf** (*[TargetSelector](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** If a faction, the faction that the guard will guard against, if an Actor Ref, the actor the guard will guard against. (Usually the PlayerFaction)
- **WarnOnlyRadius** (*[Float](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** If an actor who qualifies for the "SuspiciousOf" parm gets within this distance of the RestrictedArea, this actor will say warning dialogue.
- **ImmediateAttackRadius** (*[Float](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** If an actor who qualifies for the "SuspiciousOf" parm gets within this distance of the RestrictedArea, this actor will immediately attack.

# Notes

**Exceptions** to the warning/attacking behavior are:

- Owners (or faction owners) of the guarded reference.
- Allies/Friends of the guarding actor.

**Game Settings**

- [FAITrespassWarningTimer](/wiki/FAITrespassWarningTimer)
- [iGuardWarnings](/wiki/IGuardWarnings)

# See Also

- [HoldPosition (Procedure)](/wiki/HoldPosition_(Procedure))

