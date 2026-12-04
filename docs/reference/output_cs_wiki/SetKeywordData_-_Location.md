---
id: setkeyworddata-location
title: SetKeywordData - Location
source_url: https://ck.uesp.net/wiki/SetKeywordData_-_Location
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
- target_id: getkeyworddata-location
  text: GetKeywordData - Location
---

**Member of:** [Location Script](/wiki/Location_Script)

Sets the data attached to the specified keyword on this location.

## Syntax

```
Function SetKeywordData(Keyword akKeyword, float afData) native
```

## Parameters

- akKeyword: The [Keyword](/wiki/Keyword_Script) to query for.
- afData: The data to associate with the keyword.

## Return Value

None.

## Examples

```
; Set the data on the Cost keyword
MyHouseProperty.SetKeywordData(CostKeywordProperty, 100)
```

## See Also

- [Location Script](/wiki/Location_Script)
- [[getkeyworddata-location|GetKeywordData - Location]]
- [HasKeyword - Form](/wiki/HasKeyword_-_Form)

