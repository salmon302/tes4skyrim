---
id: getisid
title: GetIsID
source_url: https://ck.uesp.net/wiki/GetIsID
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: getbaseobject-objectreference
  text: GetBaseObject - ObjectReference
---

This function takes a form as its parameter, and returns 1 if the run-on reference's base form is the same form, or 0 otherwise. If the run-on reference is a leveled actor, then this function compares its parameter to the ActorBase that was selected for spawn, rather than to the LeveledActor form.

If the parameter isn't a valid base form (the Creation Kit lets you specify several forms that aren't), then this function exits early, returning 0.

## Papyrus Version

[[getbaseobject-objectreference|GetBaseObject - ObjectReference]]

