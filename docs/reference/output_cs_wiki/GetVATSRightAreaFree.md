---
id: getvatsrightareafree
title: GetVATSRightAreaFree
source_url: https://ck.uesp.net/wiki/GetVATSRightAreaFree
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Example
  anchor: '#example'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: getvatsfrontareafree
  text: GetVATSFrontAreaFree
- target_id: getvatsbackareafree
  text: GetVATSBackAreaFree
- target_id: getvatsleftareafree
  text: GetVATSLeftAreaFree
- target_id: getvatsvalue
  text: GetVATSValue
---

Returns the distance that the VATS (kill) camera can move before being obstructed by an object (walls, terrain, etc), starting at the target and moving away from the target's right side. This ensures that there is adequate space for the kill cam to maneuver without clipping through or hitting solid objects. Used to select the best available kill cam at the time of the kill event.

Only used on [Camera Paths](/w/index.php?title=Camera_Paths&action=edit&redlink=1).

## Example

The following would return true if there were greater than 300 game units of unobstructed space away from the target's right side.

[![Chesko confunc GetVATSRightAreaFree.jpg](/w/images/4/49/Chesko_confunc_GetVATSRightAreaFree.jpg)](/wiki/File:Chesko_confunc_GetVATSRightAreaFree.jpg)

## See Also

- [[getvatsfrontareafree|GetVATSFrontAreaFree]]
- [[getvatsbackareafree|GetVATSBackAreaFree]]
- [[getvatsleftareafree|GetVATSLeftAreaFree]]
- [[getvatsvalue|GetVATSValue]]

