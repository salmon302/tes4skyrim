---
id: travel-procedure
title: Travel (Procedure)
source_url: https://ck.uesp.net/wiki/Travel_(Procedure)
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
Actor walks to the specified location.

**The procedure completes:**
The procedure is considered done when the actor gets to the location and the duration has expired.

# Parameters

- **Destination** (*[Location](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Location to travel to.
- **RideHorseIfPossible** (*[Bool](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** If true, will ride horse if possible.

# Notes

- If the duration is set higher than 0 and the 'Must Complete' flag is checked, the actor will stand perfectly still at the destination until the duration has expired.

# See Also

- ??? None.

