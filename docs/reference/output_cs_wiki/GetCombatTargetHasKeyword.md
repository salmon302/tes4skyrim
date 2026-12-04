---
id: getcombattargethaskeyword
title: GetCombatTargetHasKeyword
source_url: https://ck.uesp.net/wiki/GetCombatTargetHasKeyword
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: actor
  text: actor
- target_id: keyword
  text: keyword
- target_id: getcombatgroupmembercount
  text: GetCombatGroupMemberCount
- target_id: getgroupmembercount
  text: GetGroupMemberCount
- target_id: getgrouptargetcount
  text: GetGroupTargetCount
- target_id: iscombattarget
  text: IsCombatTarget
---

Every [[actor|actor]] can be a member of a single *combat group*, which encompasses the actors that are fighting together as allies, and each combat group can have one or more *combat targets*.

This condition function returns 1 if the following criteria are met, or 0 otherwise:

- The function is run on an actor.
- That actor is a member of a combat group.
- That combat group has at least one target whose base form includes a given [[keyword|keyword]].

## See Also

- [[getcombatgroupmembercount|GetCombatGroupMemberCount]]
- [[getgroupmembercount|GetGroupMemberCount]]
- [[getgrouptargetcount|GetGroupTargetCount]]
- [[iscombattarget|IsCombatTarget]]

