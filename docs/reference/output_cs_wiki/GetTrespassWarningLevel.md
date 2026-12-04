---
id: gettrespasswarninglevel
title: GetTrespassWarningLevel
source_url: https://ck.uesp.net/wiki/GetTrespassWarningLevel
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Description
  anchor: '#description'
- level: 2
  title: Examples
  anchor: '#examples'
- level: 2
  title: Notes
  anchor: '#notes'
- level: 2
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: guard-procedure
  text: Guard Package
---

## Description

GetTrespassWarningLevel returns the number of warnings an actor on a [Guard Package](/wiki/Guard_(Procedure)) (or responding to trespassing or responding to an aggro radius violation) has given.

## Examples

The following would return True until the Subject has issued more than 2 warnings.
[![GetTrespassWarningLevel.JPG](/w/images/b/b8/GetTrespassWarningLevel.JPG)](/wiki/File:GetTrespassWarningLevel.JPG)

## Notes

- This Condition Function takes no input parameters.
- The Trespass Warning Level of an actor increments on the actor issuing the warning, not the trespasser.

## See Also

- [iGuardWarnings](/wiki/IGuardWarnings), for the maximum number of warnings a guard will issue.

