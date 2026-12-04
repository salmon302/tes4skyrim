---
id: getitemcount-objectreference
title: GetItemCount - ObjectReference
source_url: https://ck.uesp.net/wiki/GetItemCount_-_ObjectReference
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
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links: []
---

**Member of:** [ObjectReference Script](/wiki/ObjectReference_Script)

Returns how many of the specified item is in this reference's inventory.

## Syntax

```
int Function GetItemCount(Form akItem) native
```

## Parameters

- akItem: The item to look for in this reference's inventory.
  - If a reference, will look for just that particular reference.
  - If a base object (like armor or a weapon), it will count the how many instances of that base object are in the container
  - If a form list, it will count how many of each item in the form list is in the container and sum it all up
  - If a keyword, it will count how many items with that keyword are in the container

## Return Value

How many of said item is in this reference's inventory.

## Examples

```
if (Game.GetPlayer().GetItemCount(WeapTypeSwordKeyword) == 0)
  Debug.Trace("Player has no swords")
endIf
```

```
if (Game.GetPlayer().GetItemCount(SuperSecretPotionReference) == 0)
  Debug.Trace("Player doesn't have the super-secret potion")
endIf
```

## Notes

- If the argument akItem is a keyword and the object reference is an actor this function will fail to operate properly. A solution is to transfer the contents of the actor's inventory to a container and call the function on that container ( [Source (EN)](http://forums.bethsoft.com/topic/1441239-cant-getitemcount-on-the-pc-via-formlist-of-keywords/page__pid__22196680#entry22196680/) - [Source (FR)](http://forum.wiwiland.net/index.php?/topic/54019-getitemcount-fonctionne-sur-les-conteneurs-mais-pas-les-acteurs/#entry721717)).
- In all cases, if the object reference contains CK-Defined Leveled lists of items then this function will fail to operate properly ([Source](http://forums.bethsoft.com/topic/1444477-about-addressing-the-follower-bow-issue/))
- If the argument akItem is a keyword and the object reference contains CK-defined items (Object References) then this function will fail to operate properly ([Source](http://forums.bethsoft.com/topic/1441239-cant-getitemcount-on-the-pc-via-formlist-of-keywords/page__view__findpost__p__22215007)) : it fails to include the CK-defined inventory when GetItemCount tries to calculate its count.

- Calling this function on an objectreference from the outside of its cell will return 1 in the case of the passed in form being in a leveled list. Needs more testing.. but works fine if the player is in the same cell.

## See Also

- [ObjectReference Script](/wiki/ObjectReference_Script)
- [AddItem - ObjectReference](/wiki/AddItem_-_ObjectReference)
- [RemoveItem - ObjectReference](/wiki/RemoveItem_-_ObjectReference)
- [GetNumItems - ObjectReference](/wiki/GetNumItems_-_ObjectReference)

