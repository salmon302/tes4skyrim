---
id: wander-procedure
title: Wander (Procedure)
source_url: https://ck.uesp.net/wiki/Wander_(Procedure)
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
Actor aimlessly meanders within a specific location.

- The actor will move to the specified Location.
- The actor will exhibit wandering behavior within the specified radius of the given location.

**The procedure completes:**
Never completes.

# Parameters

- **Location** (*[Location](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Specifies where to wander. Will wander within the specific radius if a location data type is used.
- **PreferredPathOnly** (*[Bool](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** If true, actor will pick points on a preferred navmesh triangle to wander to, unless it can't find any, in which cast it will ignore this setting.
- **RideHorseIfPossible** (*[Bool](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** If true, will ride horse if possible.
- **MinimumDistance** (*[Float](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** The minimum distance from his current position that the actor will pick to wander to.

# Notes

- Almost always [Sandboxing](/wiki/Procedure_Sandbox) is preferred to wandering.

# See Also

- ??? None.

