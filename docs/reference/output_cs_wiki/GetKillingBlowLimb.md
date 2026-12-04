---
id: getkillingblowlimb
title: GetKillingBlowLimb
source_url: https://ck.uesp.net/wiki/GetKillingBlowLimb
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links:
- target_id: gethitlocation
  text: GetHitLocation
---

This Condition Function has been marked as obsolete by Skyrim developers.

If this actor has been killed, this function returns the limb that the killing blow hit. Otherwise, it returns -1. The possible "limbs" are:

0
:   Torso

1
:   Head

2
:   Eye

3
:   Look At

4
:   Fly Grab

5
:   Saddle

Tests indicate that the function is defective in the same manner as [[gethitlocation|GetHitLocation]]; it seems to only ever return -1.

