---
id: getcurrentcastingtype
title: GetCurrentCastingType
source_url: https://ck.uesp.net/wiki/GetCurrentCastingType
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: casting-type
  text: Casting Type
- target_id: casting-source
  text: Casting Source
- target_id: getcurrentdeliverytype
  text: GetCurrentDeliveryType
---

GetCurrentCastingType or GetCasting will return the [[casting-type|Casting Type]] for the spell currently equipped on the reference actor's [[casting-source|Casting Source]].

```
actorRef.GetCasting Source
```

```
 Source
  left - left hand
  right - right hand
  voice - voice/power
```

This will return the Casting Type at the specified Casting Source.

```
Casting Types
 0 - Constant Effect
 1 - Fire And Forget
 2 - Concentration
```

## *See Also*

[[getcurrentdeliverytype|GetCurrentDeliveryType]]

