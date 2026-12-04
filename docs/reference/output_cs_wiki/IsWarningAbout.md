---
id: iswarningabout
title: IsWarningAbout
source_url: https://ck.uesp.net/wiki/IsWarningAbout
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links:
- target_id: guard-procedure
  text: '"guard" AI procedure'
---

This function takes a single [FormList](/wiki/FormList) parameter. It returns 1 if all of the following are true, or 0 otherwise:

- It is being run on an actor.
- That actor's current ["guard" AI procedure](/wiki/Guard_(Procedure)) is directing them to warn the condition parameter not to trespass into a restricted area.

Further reverse-engineering is needed to know how the condition parameter is used (e.g. whether it's a list of ActorBases, placed Actor refs, Factions, or something else).

