---
id: hasassociationtype
title: HasAssociationType
source_url: https://ck.uesp.net/wiki/HasAssociationType
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Description
  anchor: '#description'
- level: 2
  title: 'Syntax:'
  anchor: '#syntax'
- level: 2
  title: 'Example:'
  anchor: '#example'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links: []
---

## Description

Returns whether or not actor has an association to another actor.

## Syntax:

```
[ActorID.] HasAssociationType ActorID AssociationTypeID
```

## Example:

```
ActorRef.HasAssociationType Player 000143CA (Spouse)
```

Returns true if the two actors have a relationship with the specifed association type.

## Papyrus Version

[HasAssociation - Actor](/wiki/HasAssociation_-_Actor)

## See Also

[Association Type](/wiki/Association_Type)

