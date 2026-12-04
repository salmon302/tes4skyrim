---
id: setpcexpelled
title: SetPCExpelled
source_url: https://ck.uesp.net/wiki/SetPCExpelled
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: getpcexpelled
  text: GetPCExpelled
---

**Syntax:**

```
SetPCExpelled FactionID iFlag
```

**Example:**

```
SetPCExpelled DarkBrotherhood 1
```

When iFlag is 1, expels the player from the specified faction, and sets the "expelled" flag to true.

When iFlag is 0, clears the "expelled" flag.

## See Also

[[getpcexpelled|GetPCExpelled]]

## Papyrus Version

[SetPCExpelled - Faction](/wiki/SetPCExpelled_-_Faction)

