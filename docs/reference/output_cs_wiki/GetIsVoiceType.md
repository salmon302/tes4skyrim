---
id: getisvoicetype
title: GetIsVoiceType
source_url: https://ck.uesp.net/wiki/GetIsVoiceType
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
outbound_links: []
---

## Description

GetIsVoiceType returns 1 if the calling actor has the specified voice type. It will also accept a FormList as a parameter and will return true if the calling actor's voicelist appears in the supplied formlist.

## Syntax

```
GetIsVoiceType VoiceType
```

```
GetIsVoiceType FormListOfVoiceTypes
```

## Examples

```
GetIsVoiceType 00013AE7 (FemaleNord)    ; returns 1 if actor has the FemaleNord voice type
```

## Notes

- None at this time

