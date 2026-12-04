---
id: eat-procedure
title: Eat (Procedure)
source_url: https://ck.uesp.net/wiki/Eat_(Procedure)
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 1
  title: Behavior
  anchor: '#behavior'
- level: 1
  title: Parameters
  anchor: '#parameters'
- level: 1
  title: Notes
  anchor: '#notes'
- level: 1
  title: See Also
  anchor: '#see-also'
outbound_links:
- target_id: hasbeeneaten
  text: HasBeenEaten
---

|  |  |
| --- | --- |
| [200px Alert image.png](/wiki/File:200px_Alert_image.png) | **TAKE NOTICE!** This article has been flagged as incomplete or inaccurate. Take any information here with a grain of salt. Help out! If you have the knowledge needed, please edit this article so we can remove the Incomplete flag. |

# Behavior

**Description:**
Actor eats food.

**The procedure completes:**
??? ToDo

# Parameters

- **FoodType** (*[TargetSelector](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** What type of food to eat
- **CreateFakeFood** (*[Bool](/wiki/Category:Package_Templates#Procedure_Parameter_Types)*)**:** Can the actor "create" food even if he has none in his inventory? Usually TRUE. **NOTE:** If this is true, then the actor will not eat food from his inventory or from the environment even if it is available, regardless of any other flags set on the package.

# Notes

- None

# See Also

- [Category:Settings](/wiki/Category:Settings) for various "eat" time controls.
- [StartCannibal - Actor](/wiki/StartCannibal_-_Actor) for eating non-food items.
- [[hasbeeneaten|HasBeenEaten]] conditional function.

