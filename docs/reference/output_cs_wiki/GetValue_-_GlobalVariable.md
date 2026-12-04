---
id: getvalue-globalvariable
title: GetValue - GlobalVariable
source_url: https://ck.uesp.net/wiki/GetValue_-_GlobalVariable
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

**Member of:** [GlobalVariable Script](/wiki/GlobalVariable_Script)

Gets the current value of this global object.

## Syntax

```
float Function GetValue() native
```

## Parameters

None.

## Return Value

The current value the global holds.

## Examples

```
; Obtain the current time of day
float timeOfDay = TimeOfDayGlobalProperty.GetValue()
```

## See Also

- [GlobalVariable Script](/wiki/GlobalVariable_Script)
- [GetValueInt - GlobalVariable](/wiki/GetValueInt_-_GlobalVariable)
- [SetValue - GlobalVariable](/wiki/SetValue_-_GlobalVariable)

