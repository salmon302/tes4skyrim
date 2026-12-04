---
id: getdistance
title: GetDistance
source_url: https://ck.uesp.net/wiki/GetDistance
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 3
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: unit
  text: units
---

Returns the distance in [[unit|units]] from the calling object to the Reference "ObjectID".

**Syntax:**

```
GetDistance ObjectID
```

**Examples:**

```
GetDistance TestMarkerRef
```

```
Set distance to GetDistance Player
```

```
Ref Actor

Begin OnActivate
  set Actor to GetActionRef
  if Getdistance Actor > 70
    messagebox "Come closer my friend"
  endif
end
```

### Papyrus Version

[ObjectReference.GetDistance (Papyrus)](/wiki/ObjectReference.GetDistance_(Papyrus))

