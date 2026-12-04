---
id: getdetected
title: GetDetected
source_url: https://ck.uesp.net/wiki/GetDetected
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Example
  anchor: '#example'
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: isdetectedby-actor
  text: IsDetectedBy_-_Actor
---

Returns 1 if the "TARGET" actor is detected by the actor chosen as the "Run On" reference.

## Example

Used in Story Manager's Kill Actor event, the following condition function would check if the player was undetected by the actor they killed.

[![B1gBadDaddy GetDetected.PNG](/w/images/4/40/B1gBadDaddy_GetDetected.PNG)](/wiki/File:B1gBadDaddy_GetDetected.PNG)

## Notes

- The condition function does not relate to sneaking. Whether sneaking or not, the target actor can be undetected.
- This function does not account for whether the actor can actually *see* the target. It might return 1 even if there is a building between the "Run On" reference and the target. To account for that, it may be necessary to use [GetLineOfSight](/wiki/GetLineOfSight).

## See Also

- [[isdetectedby-actor|IsDetectedBy\_-\_Actor]]

