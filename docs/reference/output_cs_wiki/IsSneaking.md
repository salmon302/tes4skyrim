---
id: issneaking
title: IsSneaking
source_url: https://ck.uesp.net/wiki/IsSneaking
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Parameters
  anchor: '#parameters'
- level: 2
  title: Return Value
  anchor: '#return-value'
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
- target_id: isrunning
  text: IsRunning
- target_id: issprinting
  text: IsSprinting
---

Checks to see whether the actor is currently sneaking.

## Parameters

None

## Return Value

Returns 1 if the actor is sneaking.

## Notes

- This condition may cause a CTD if it is evaluated on [TalkingActivator](/wiki/TalkingActivator)s. As a workaround, put other conditions that will filter out any potential TalkingActivators earlier in the conditions list.

## See Also

- [[isrunning|IsRunning]]
- [[issprinting|IsSprinting]]

## Papyrus Version

- [IsSneaking - Actor](/wiki/IsSneaking_-_Actor)

