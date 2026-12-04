---
id: getisreference
title: GetIsReference
source_url: https://ck.uesp.net/wiki/GetIsReference
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links:
- target_id: getisid
  text: GetIsID
---

**Syntax:**

```
GetIsReference ReferenceID
```

**Example:**

```
 if GetIsReference NPC1 == 1
   messagebox "I am NPC 1"
 elseif GetIsReference NPC2 == 1
   messagebox "I am NPC 2"
 else
   messagebox "I am NPC 3"
 endif
```

Returns 1 if the calling object is the specified reference. As opposed to [[getisid|GetIsID]], which checks against the base object ID as defined in the object window, this function takes a specific reference as a parameter. The reference must be persistent.

