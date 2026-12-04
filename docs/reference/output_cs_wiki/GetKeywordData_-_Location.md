---
id: getkeyworddata-location
title: GetKeywordData - Location
source_url: https://ck.uesp.net/wiki/GetKeywordData_-_Location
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
outbound_links:
- target_id: setkeyworddata-location
  text: SetKeywordData - Location
---

**Member of:** [Location Script](/wiki/Location_Script)

Obtains the data attached to the specified keyword on this location.

## Syntax

```
float Function GetKeywordData(Keyword akKeyword) native
```

## Parameters

- akKeyword: The [Keyword](/wiki/Keyword_Script) to query for.

## Return Value

The data attached to the specified keyword on this location.

## Examples

```
; Obtain the data on the Cost keyword
float houseCost = MyHouseProperty.GetKeywordData(CostKeywordProperty)
```

## See Also

- [Location Script](/wiki/Location_Script)
- [HasKeyword - Form](/wiki/HasKeyword_-_Form)
- [[setkeyworddata-location|SetKeywordData - Location]]

