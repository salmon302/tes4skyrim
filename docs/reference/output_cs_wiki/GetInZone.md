---
id: getinzone
title: GetInZone
source_url: https://ck.uesp.net/wiki/GetInZone
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Description
  anchor: '#description'
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Examples
  anchor: '#examples'
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Reference
  anchor: '#reference'
outbound_links:
- target_id: encounter-zone
  text: Encounter Zone
---

## Description

**GetInZone** returns a 1 if the designated target is in the [[encounter-zone|Encounter Zone]].

## Syntax

```
[REF.]GetInZone EncounterZoneID
```

## Examples

```
"FredRef.GetInZone 00038AB1" (BleakFallsBarrowZone)    ; returns 1 if FredRef is currently in a cell attached to the BleakFallsBarrowZone
```

## Notes

- None at this time

## See Also

## Reference

None provided.

