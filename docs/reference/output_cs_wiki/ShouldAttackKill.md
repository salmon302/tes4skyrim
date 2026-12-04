---
id: shouldattackkill
title: ShouldAttackKill
source_url: https://ck.uesp.net/wiki/ShouldAttackKill
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Parameters
  anchor: '#parameters'
- level: 2
  title: Return Value
  anchor: '#return-value'
- level: 2
  title: Example
  anchor: '#example'
- level: 2
  title: Notes
  anchor: '#notes'
outbound_links: []
---

Checks to see if the incoming attack will kill the target.

## Parameters

- Target: The target of the attack.

## Return Value

Returns 1 if the attack will kill the target.

## Example

**ShouldAttackKill** used as a condition function in a perk to make all potentially lethal attacks on the Player deal no damage.

[![Shouldattackkill example.jpeg](/w/images/0/0f/Shouldattackkill_example.jpeg)](/wiki/File:Shouldattackkill_example.jpeg)

## Notes

- Only works on physical attacks
- Initial testing has shown that this function only works when run on the Player
- Disassembly suggests that if the target is already dead, this function returns true.

