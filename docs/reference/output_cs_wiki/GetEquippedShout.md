---
id: getequippedshout
title: GetEquippedShout
source_url: https://ck.uesp.net/wiki/GetEquippedShout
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
- target_id: equipshout
  text: EquipShout
- target_id: teachword
  text: TeachWord
- target_id: getequippedshout-actor
  text: GetEquippedShout - Actor
---

GetEquippedShout allows you to compare the reference actor's currently equipped shout with the specified shout.

```
[actor].GetEquippedShout ShoutID
```

This'll be true (1.0) if the actor's currently equipped shout is ShoutID, false (0.0) if it's not.

## Notes

- Note, that specifying a shout in conditions (in CK or other editors) is not neccessary - you can check if any shout is equipped by not specifying one (i.e. leaving the parameter as invalid or null) and checking if the function equals to 0 - the condition will be true if no shout is equipped; and vice versa, checking if the function not equals to 0 will return true if any shout is equipped.

## *See Also*

[[equipshout|EquipShout]]

[[teachword|TeachWord]]

## Papyrus Version

[[getequippedshout-actor|GetEquippedShout - Actor]]

