---
id: getcauseofdeath
title: GetCauseofDeath
source_url: https://ck.uesp.net/wiki/GetCauseofDeath
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links: []
---

This function is meant to be used on an actor, and checks an optional per-actor data structure used to track information about actor deaths, dismemberment, and cannibalism (including werewolf feeding). The function returns the value of an enum somewhere in that data structure. The range of possible values, and the meanings of those values, are unknown at this time.

The default value of the enumeration is -1. If the function is run on something that isn't an actor, or if the actor lacks the data structure in question, then this function returns -1.

