---
id: getreference-referencealias
title: GetReference - ReferenceAlias
source_url: https://ck.uesp.net/wiki/GetReference_-_ReferenceAlias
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

**Member of:** [ReferenceAlias Script](/wiki/ReferenceAlias_Script)

Attempts to retrive the object reference this alias is pointing at. If it has not been resolved to a reference, it will return None.

## Syntax

```
ObjectReference Function GetReference() native
ObjectReference Function GetRef()
	return GetReference()
endFunction
```

## Parameters

None

## Return Value

The [ObjectReference](/wiki/ObjectReference_Script) this alias is pointing at, or None if the alias has not been resolved.

## Examples

```
; Get the reference the alias points at
ObjectReference bossRef = BossAlias.GetReference()
```

## See Also

- [ReferenceAlias Script](/wiki/ReferenceAlias_Script)

