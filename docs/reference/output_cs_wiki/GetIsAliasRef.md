---
id: getisaliasref
title: GetIsAliasRef
source_url: https://ck.uesp.net/wiki/GetIsAliasRef
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: getreference-referencealias
  text: GetReference - ReferenceAlias
---

**Syntax:**

```
[RefID.]GetIsAliasRef RefAliasName
```

**Example:**

```
GetIsAliasRef Questgiver
```

Returns 1 if the reference is currently assigned to the specified [Reference Alias](/wiki/Reference_Alias).

Note that this function is only valid when used on a condition or script which is owned by a quest.

## Papyrus Version

[[getreference-referencealias|GetReference - ReferenceAlias]]

