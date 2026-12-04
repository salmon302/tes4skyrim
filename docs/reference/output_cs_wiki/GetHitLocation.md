---
id: gethitlocation
title: GetHitLocation
source_url: https://ck.uesp.net/wiki/GetHitLocation
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links: []
---

This condition function has been marked as obsolete by Skyrim developers.

Disassembly of the executable indicates that the function checks the last hit that the subject actor took, and returns the body part type that was hit (e.g. 0 for Torso). However, the data is either not set or not retained for very long, so this function seems to only ever return -1 in practice.

