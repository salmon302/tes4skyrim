---
id: doesnotexist
title: DoesNotExist
source_url: https://ck.uesp.net/wiki/DoesNotExist
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links: []
---

This condition returns 1.0 if the thing it is used on does not exist, or 0.0 otherwise. It would be primarily useful when checking whether an alias has failed to fill.

Internally, it just compares a pointer to `nullptr`.

