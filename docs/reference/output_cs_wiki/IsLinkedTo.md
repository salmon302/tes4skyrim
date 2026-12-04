---
id: islinkedto
title: IsLinkedTo
source_url: https://ck.uesp.net/wiki/IsLinkedTo
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links:
- target_id: keyword
  text: keyword
---

This condition function runs on a reference (the "subject"), and accepts two arguments: a reference ("argument-ref") and a keyword. The function retrieves the subject's linked ref for the specified [[keyword|keyword]]; if that linked ref is the argument-ref, then the condition function returns 1.0. Otherwise, the condition function returns 0.0.

The equivalent Papyrus code using [ObjectReference.GetLinkedRef(...)](/wiki/GetLinkedRef_-_ObjectReference) would be:

```
   ; given: myRef.IsLinkedTo otherRef myKeyword
   ;
   Bool bIsLinked = myRef.GetLinkedRef(myKeyword) == otherRef
```

