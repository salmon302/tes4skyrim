---
id: ischild-location
title: IsChild - Location
source_url: https://ck.uesp.net/wiki/IsChild_-_Location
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

**Member of:** [Location Script](/wiki/Location_Script)

Returns if the other location is a child of this one. If they are the same location, the function returns false.

## Syntax

```
bool Function IsChild(Location akOther) native
```

## Parameters

- akOther: The other location to look at.

## Return Value

Returns if the other location is a child of this one.

## Examples

```
; Is my house a child of the Batooine location?
if (BatooineProperty.IsChild(MyHouseProperty))
  Debug.Trace("My house is a child of the Batooine location")
endIf
```

```
Bool Function HasLocation(Location akLocation, Location akOtherLocation)
; Does the same thing as ischild, but checks if the location is none.
if akLocation && akOtherLocation != none
	if akLocation.isChild(akOtherLocation)
		return true
	else
		return false
	endif
else
	return false
endif

EndFunction
```

## Notes

- This function will return true if the TamrielLocation is the calling location, even though the Parent location set on the passed-in (akOther) location's form is not set to TamrielLocation. This is because this function checks whatever is the parent location of the parent location of the passed-in location. To better explain this: RiverwoodLocation's parent location is WhiterunHoldLocation, while WhiterunHoldLocation's parent is TamrielLocation. This function will return true for either of them for RiverwoodLocation. So, if you want to know if a particular is a parent, do not use Tamriel unless you really want to know if Tamriel is the parent.

## See Also

- [Location Script](/wiki/Location_Script)
- [HasCommonParent - Location](/wiki/HasCommonParent_-_Location)
- [IsSameLocation - Location](/wiki/IsSameLocation_-_Location)
- [Location Hierarchy](/wiki/Location_Hierarchy)

