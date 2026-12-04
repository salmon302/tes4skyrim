---
id: getfactionreaction-actor
title: GetFactionReaction - Actor
source_url: https://ck.uesp.net/wiki/GetFactionReaction_-_Actor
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
- target_id: actor-script
  text: Actor Script
---

**Member of:** [[actor-script|Actor Script]]

Get the faction-based reaction between this actor and another.

## Syntax

```
int Function GetFactionReaction(Actor akOther) native
```

## Parameters

- akOther: The other actor to determine our faction-based reaction with.

## Return Value

The faction-based reaction between the two actors.

The following values are returned: (Will eventually be an enum)

- 0: Neutral
- 1: Enemy
- 2: Ally
- 3: Friend

## Examples

```
; Print a message if Jake's faction is a friend of Bob's faction
if (Bob.GetFactionReaction(Jake) == 3) ; 3 = Friend
  Debug.Trace("Bob is a friend of Jake")
endIf
```

## See Also

- [[actor-script|Actor Script]]

