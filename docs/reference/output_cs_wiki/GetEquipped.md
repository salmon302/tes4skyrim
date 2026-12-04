---
id: getequipped
title: GetEquipped
source_url: https://ck.uesp.net/wiki/GetEquipped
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
- target_id: onequipped-objectreference
  text: OnEquipped - ObjectReference
- target_id: isequipped-actor
  text: IsEquipped - Actor
---

**Syntax:**

```
[ActorID.]GetEquipped ObjectID
```

Returns 1 as long as the calling actor has equipped ObjectID.

## Notes

- Calling this on a non-equippable ref (such as a spell) will halt the script.

- GetEquipped condition does not work for items in the left hand.

## See Also

- [[onequipped-objectreference|OnEquipped - ObjectReference]]
- [OnActorEquip](/w/index.php?title=OnActorEquip&action=edit&redlink=1)

## Papyrus Version

[[isequipped-actor|IsEquipped - Actor]]

