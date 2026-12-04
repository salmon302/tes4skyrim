---
id: getvmquestvariable
title: GetVMQuestVariable
source_url: https://ck.uesp.net/wiki/GetVMQuestVariable
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Example
  anchor: '#example'
outbound_links: []
---

Returns the value of a quest variable.

## Example

In order to use a property in dialog conditions, you must use keyword "Conditional" in both scriptname and property. Only int, float, and bool properties can be used in this way.

```
Scriptname MyQuestScript extends Quest Conditional

Int Property myInt Auto Conditional
```

