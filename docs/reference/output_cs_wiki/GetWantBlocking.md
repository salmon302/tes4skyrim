---
id: getwantblocking
title: GetWantBlocking
source_url: https://ck.uesp.net/wiki/GetWantBlocking
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: isblocking
  text: IsBlocking
---

**Syntax:**

```
 [ActorID.]GetWantBlocking
```

## Notes

- While [[isblocking|IsBlocking]] is if the actor is blocking or not, GetWantBlocking is instead if the actor wants to block, they may or may not actually be blocking (The actor could be Staggered, Paralysed, knocked down, or in any other state that would deny them from blocking and this function would still return true(1).)

## See Also

[[isblocking|IsBlocking]]

