---
id: getcurrentdeliverytype
title: GetCurrentDeliveryType
source_url: https://ck.uesp.net/wiki/GetCurrentDeliveryType
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: deliverytype
  text: DeliveryType
- target_id: casting-source
  text: Casting Source
- target_id: getcurrentcastingtype
  text: GetCurrentCastingType
---

GetCurrentDeliveryType or GetDelivery will return the [[deliverytype|DeliveryType]] for the spell currently equipped on the reference actor's [[casting-source|Casting Source]].

**Syntax**

```
actorRef.GetDelivery Source
```

```
 Source
  left - left hand
  right - right hand
  voice - voice/power
```

This will return the Delivery Type at the Right Casting Source.

```
Delivery types
  0 - Self
  1 - Contact
  2 - Aimed
  3 - Target Actor
  4 - Target Location
```

## *See Also*

[[getcurrentcastingtype|GetCurrentCastingType]]

