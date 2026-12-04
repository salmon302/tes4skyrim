---
id: getequippeditemtype
title: GetEquippedItemType
source_url: https://ck.uesp.net/wiki/GetEquippedItemType
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Return Value
  anchor: '#return-value'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: getequippeditemtype-actor
  text: GetEquippedItemType - Actor
---

Returns the type of item the target has equipped in their hand.

## Syntax

```
<ref>.GetEquippedItemType <hand>
```

- <hand>: Which hand to check. Can be either "Left" or "Right".

## Return Value

0: Nothing

1: One-handed sword

2: One-handed dagger

3: One-handed axe

4: One-handed mace

5: Two-handed sword

6: Two-handed axe/mace

7: Bow

8: Staff

9: Magic spell

10: Shield

11: Torch

12: Crossbow

## Papyrus Version

[[getequippeditemtype-actor|GetEquippedItemType - Actor]]

