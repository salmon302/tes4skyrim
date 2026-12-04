---
id: ignorefriendlyhits-objectreference
title: IgnoreFriendlyHits - ObjectReference
source_url: https://ck.uesp.net/wiki/IgnoreFriendlyHits_-_ObjectReference
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Parameters
  anchor: '#parameters'
- level: 2
  title: Return Value
  anchor: '#return-value'
- level: 2
  title: Examples
  anchor: '#examples'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links: []
---

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Flags this reference as ignoring (or not ignoring) friendly hits. In other words, it won't turn hostile after several hits from a friendly opponent.

## Syntax

```
Function IgnoreFriendlyHits(bool abIgnore = true) native
```

## Parameters

- abIgnore: Whether to ignore friendly hits or not.
  - **Default**: True

## Return Value

None.

## Examples

```
; Tells this reference to ignore friendly hits
TempReference.IgnoreFriendlyHits()
```

```
; Tells this reference to no longer ignore friendly hits
TempReference.IgnoreFriendlyHits(false)
```

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [IsIgnoringFriendlyHits - ObjectReference](/wiki/IsIgnoringFriendlyHits_-_ObjectReference)

