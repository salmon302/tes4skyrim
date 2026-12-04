---
id: pathing-tests
title: Pathing Tests
source_url: https://ck.uesp.net/wiki/Pathing_Tests
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 1
  title: Basic Pathing Test
  anchor: '#basic-pathing-test'
outbound_links: []
---

**Pathing Tests** can be found in the Navmesh dropdown menu or by clicking on the [![Jb NavmeshButtonTestNavmesh.jpg](/w/images/f/fd/Jb_NavmeshButtonTestNavmesh.jpg)](/wiki/File:Jb_NavmeshButtonTestNavmesh.jpg) button on the navmesh toolbar.

# Basic Pathing Test

- Toggle Navmesh Editing mode on (**"CTRL+E"** or [![Jb NavmeshButtonToggleNavmesh.jpg](/w/images/a/a3/Jb_NavmeshButtonToggleNavmesh.jpg)](/wiki/File:Jb_NavmeshButtonToggleNavmesh.jpg))
- Toggle **Select Triangles** on (**"T"** or [![Jb NavmeshButtonToggleTriangleSelect.jpg](/w/images/7/71/Jb_NavmeshButtonToggleTriangleSelect.jpg)](/wiki/File:Jb_NavmeshButtonToggleTriangleSelect.jpg))
- Toggle **Pathing Test** on ([![Jb NavmeshButtonToggleTestPathing.jpg](/w/images/6/6d/Jb_NavmeshButtonToggleTestPathing.jpg)](/wiki/File:Jb_NavmeshButtonToggleTestPathing.jpg))
- The following dialog should pop up:

[![Jb NavmeshTestPathingDialog.jpg](/w/images/5/58/Jb_NavmeshTestPathingDialog.jpg)](/wiki/File:Jb_NavmeshTestPathingDialog.jpg)

- You can **Choose Actor** and pick an actor that you want to test. In the example above, a LvlDraugrMeleeAllFemale was chosen.
- Once an actor is chosen, the actor's attributes are placed into the Test Radius and Test Height boxes.
- To test the pathing, Right Click on a triangle and then Right Click on another triangle.
- If the actor can path successfully, a green path will be created (shown below):

[![Jb NavmeshTestPathingExample1a.jpg](/w/images/thumb/9/92/Jb_NavmeshTestPathingExample1a.jpg/695px-Jb_NavmeshTestPathingExample1a.jpg)](/wiki/File:Jb_NavmeshTestPathingExample1a.jpg)

- If the actor is unsuccessful, a yellow path will be created and broken where the path failed (show below):

[![Jb NavmeshTestPathingExample1b.jpg](/w/images/thumb/b/b4/Jb_NavmeshTestPathingExample1b.jpg/695px-Jb_NavmeshTestPathingExample1b.jpg)](/wiki/File:Jb_NavmeshTestPathingExample1b.jpg)

:   :   |  |  |
        | --- | --- |
        | [Protip.jpg](/wiki/File:Protip.jpg) | When doing pathing tests, there are a few things to remember:  1. ALWAYS choose an actor! Remember that if you have large creatures in your mod, you will need to use them for pathing tests (in areas you want the big boys to be). 2. If you can't path between two points, see if a shorter path will work in the same spot. The fat yellow line may show a break in the wrong tri - you may have to fix a tri further down to make that break go away. 3. Pathing is difficult in narrow areas - if the space is not wide enough, you'll have to move objects. Remember any havok items and furniture are ignored by pathing tests, so don't worry about those. 4. Sometimes everything looks good, but no matter how you pattern your edges, you just can't get through a certain spot. The simplest thing to do is to delete the offending tris and then use edge-select (G) to double-click both edges on either side of the gap, and let the CK fill that spot in. It will usually work (Even if the CK builds the exact same tris you had!) 5. Most importantly - IF IT AIN'T BROKE, DON'T FIX IT! The auto-gen can make ugly navmeshes, but try pathing on them before redoing them. |

