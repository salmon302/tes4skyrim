---
id: getallowworldinteractions
title: GetAllowWorldInteractions
source_url: https://ck.uesp.net/wiki/GetAllowWorldInteractions
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links:
- target_id: package-flags
  text: AI package flags
- target_id: isinfavorstate
  text: IsInFavorState
---

This function returns 1 if it's run on an actor who meets any of the following criteria, 1 if it's run on something that isn't an actor, or 0 otherwise.

- The actor's current [[package-flags|AI package flags]] have the "world interactions" box checked.
- [[isinfavorstate|IsInFavorState]] would return 1 if run on this actor at this moment.

