---
id: getvmscriptvariable
title: GetVMScriptVariable
source_url: https://ck.uesp.net/wiki/GetVMScriptVariable
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Examples
  anchor: '#examples'
outbound_links: []
---

Returns the value of a selected script variable.

**IMPORTANT:** This condition will not work properly if the target object is currently in a container.

## Examples

- In order to use a script Property as a condition, you must use the "Conditional" Keyword when declaring the ScriptName and Property.

```
ScriptName MyScriptName extends ObjectReference Conditional

Int Property MyInt Auto Conditional
```

