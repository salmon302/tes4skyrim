---
id: getactorvalueinfo
title: GetActorValueInfo
source_url: https://ck.uesp.net/wiki/GetActorValueInfo
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Syntax
  anchor: '#syntax'
- level: 2
  title: Examples
  anchor: '#examples'
- level: 2
  title: Notes
  anchor: '#notes'
outbound_links:
- target_id: getactorvalue
  text: GetActorValue
---

**GetAVInfo** is similar to [[getactorvalue|GetActorValue]] and the syntax is basically the same, but getavinfo outputs a lot more information about the given actor value in the console.

In the output you'll see the current & computed base values. In addition, you'll see the values that make up the base value, including the amount from the actor base (i.e. the amount autocalced or entered into the Creation Kit), the result of the derivation function if any, the value as overridden by calling setav if any, whether or not the derived value is added to the base, and finally the three modifiers.

## Syntax

```
[ActorRef.]GetActorValueInfo StatName
[ActorRef.]GetAVInfo StatName
```

## Examples

```
Player.getavinfo health
```

## Notes

- None at this time.

