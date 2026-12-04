---
id: getnumericpackagedata
title: GetNumericPackageData
source_url: https://ck.uesp.net/wiki/GetNumericPackageData
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Reference
  anchor: '#reference'
outbound_links: []
---

**GetNumericPackageData** returns the value of package data. This is only a meaningful function check for conditions on packages or procedures inside packages.

If the selected Package Data is of *Int* or *Float* type, then this function returns the Package Data's value. If the selected Package Data is of *Bool* type, then this function returns either 0 (for False) or 1 (for True). In all other situations, this function returns 0.

## Notes

Primary use is to create procedure tree "switches" based on ints or bools.

## See Also

## Reference

None provided.

