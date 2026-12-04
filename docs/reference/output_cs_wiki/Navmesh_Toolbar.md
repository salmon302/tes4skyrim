---
id: navmesh-toolbar
title: Navmesh Toolbar
source_url: https://ck.uesp.net/wiki/Navmesh_Toolbar
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links:
- target_id: main-toolbar
  text: Main Toolbar
- target_id: pathing-tests
  text: Test Pathing
- target_id: select-triangle-by-index
  text: Select Triangle by Index
---

Pressing [![Jbrowne MainNavmesh.jpg](/w/images/2/23/Jbrowne_MainNavmesh.jpg)](/wiki/File:Jbrowne_MainNavmesh.jpg) on the [[main-toolbar|Main Toolbar]] toggles Navmesh editing mode (brings up the Navmesh Toolbar). The Navmesh Toolbar buttons are explained below, but be sure to also check out the [Navmesh Cheat Sheet](/wiki/Navmesh_Cheat_Sheet).

[![Jbrowne IconNavmeshToolBar.jpeg](/w/images/f/f5/Jbrowne_IconNavmeshToolBar.jpeg)](/wiki/File:Jbrowne_IconNavmeshToolBar.jpeg)

- [![Jb NavmeshButtonToggleTriangleSelect.jpg](/w/images/7/71/Jb_NavmeshButtonToggleTriangleSelect.jpg)](/wiki/File:Jb_NavmeshButtonToggleTriangleSelect.jpg) **Select Triangles:** Allows user to select Triangles in the navmesh.
- [![Jb NavmeshButtonToggleVertexSelect.jpg](/w/images/a/a7/Jb_NavmeshButtonToggleVertexSelect.jpg)](/wiki/File:Jb_NavmeshButtonToggleVertexSelect.jpg) **Select Vertices:** Allows user to select Vertices in the navmesh.
- [![Jb NavmeshButtonToggleEdgeSelect.jpg](/w/images/9/92/Jb_NavmeshButtonToggleEdgeSelect.jpg)](/wiki/File:Jb_NavmeshButtonToggleEdgeSelect.jpg) **Select Edges:** Allows user to select Edges in the navmesh.
- [![Jb NavmeshButtonViewMode01.jpg](/w/images/4/41/Jb_NavmeshButtonViewMode01.jpg)](/wiki/File:Jb_NavmeshButtonViewMode01.jpg) **Standard View Mode:** Navmesh is displayed normally.
- [![Jb NavmeshButtonViewMode02.jpg](/w/images/4/4d/Jb_NavmeshButtonViewMode02.jpg)](/wiki/File:Jb_NavmeshButtonViewMode02.jpg) **Transparent View Mode:** Navmesh is displayed as transparent, making it easier to see the navmesh while editing.
- [![Jb NavmeshButtonViewMode03.jpg](/w/images/3/39/Jb_NavmeshButtonViewMode03.jpg)](/wiki/File:Jb_NavmeshButtonViewMode03.jpg) **Navmesh Only View Mode:** Hides everything except the navmesh. Useful for finding any errors in the navmesh.
- [![Jb NavmeshButtonToggleTestPathing.jpg](/w/images/6/6d/Jb_NavmeshButtonToggleTestPathing.jpg)](/wiki/File:Jb_NavmeshButtonToggleTestPathing.jpg) **[[pathing-tests|Test Pathing]]:** Must be in Triangle Select Mode to use this. Tool used to test paths based on actor size.
- [![Jb NavmeshButtonBalance.jpg](/w/images/9/9b/Jb_NavmeshButtonBalance.jpg)](/wiki/File:Jb_NavmeshButtonBalance.jpg) **Balance for Optimization:** Flips and creates edges that simplify the navmesh (useful for getting rid of "spider webbing"). Be sure to check your navmesh for errors afterwards, sometimes this command gives unwanted results.
- [![Jb NavmeshButtonFindCover.jpg](/w/images/2/24/Jb_NavmeshButtonFindCover.jpg)](/wiki/File:Jb_NavmeshButtonFindCover.jpg) **Find Cover Edges for Current Cell:** Finds cover in all navmeshes in the loaded cell.
- [![Jb NavmeshButtonFinalize.jpg](/w/images/2/2f/Jb_NavmeshButtonFinalize.jpg)](/wiki/File:Jb_NavmeshButtonFinalize.jpg) **Finalize Current Cell's Navmeshes:** Finalizes loaded cell's navmeshes.
- [![Jb NavmeshButtonOpenNavmeshGeneration.jpg](/w/images/f/fb/Jb_NavmeshButtonOpenNavmeshGeneration.jpg)](/wiki/File:Jb_NavmeshButtonOpenNavmeshGeneration.jpg) **Open Navmesh Generation Dialog:**
- [![Jb NavmeshButtonOpenAdvanced.jpg](/w/images/3/3a/Jb_NavmeshButtonOpenAdvanced.jpg)](/wiki/File:Jb_NavmeshButtonOpenAdvanced.jpg) **Open Advanced Navmesh Generation Dialog:**
- [![Jb NavmeshButtonToggleFloodFill.jpg](/w/images/0/0f/Jb_NavmeshButtonToggleFloodFill.jpg)](/wiki/File:Jb_NavmeshButtonToggleFloodFill.jpg) **Flood Fill:** Select a triangle on a navmesh and click this icon to select all triangles in the navmesh.
- [![Jb NavmeshButtonToggleInverseFloodFill.jpg](/w/images/f/f8/Jb_NavmeshButtonToggleInverseFloodFill.jpg)](/wiki/File:Jb_NavmeshButtonToggleInverseFloodFill.jpg) **Inverse Flood Fill:** Select a triangle on a navmesh and click this icon. All triangles NOT on the same navmesh as the selected triangle will be selected.
- [![Jb NavmeshButtonDeleteSelected.jpg](/w/images/3/3d/Jb_NavmeshButtonDeleteSelected.jpg)](/wiki/File:Jb_NavmeshButtonDeleteSelected.jpg) **Delete Selected Vertices/Triangles:** Edges cannot be deleted, only vertices and triangles.
- [![Jb NavmeshButtonDeselect.jpg](/w/images/8/8a/Jb_NavmeshButtonDeselect.jpg)](/wiki/File:Jb_NavmeshButtonDeselect.jpg) **Deselect:**
- [![Jb NavmeshButtonCutSelectedObject.jpg](/w/images/9/90/Jb_NavmeshButtonCutSelectedObject.jpg)](/wiki/File:Jb_NavmeshButtonCutSelectedObject.jpg) **Cut Selected Object:** Select an Object by holding CTRL-ALT and then Left Clicking on the object. Pressing this icon after a selection has been made will attempt to cut the navmesh around that object. Results may vary and it might be easier to navmesh around the object(s) by hand.
- [![Jb NavmeshButtonFindTriangle.jpg](/w/images/a/ac/Jb_NavmeshButtonFindTriangle.jpg)](/wiki/File:Jb_NavmeshButtonFindTriangle.jpg) **Find Triangle:** Brings up the [[select-triangle-by-index|Select Triangle by Index]] dialog.
- [![Jb NavmeshButtonCreateTriangle.jpg](/w/images/0/09/Jb_NavmeshButtonCreateTriangle.jpg)](/wiki/File:Jb_NavmeshButtonCreateTriangle.jpg) **Create Triangle/Quad:** Creates a triangle when three vertices are selected (or a quad if four vertices are selected).
- [![Jb NavmeshButtonDropVertices.jpg](/w/images/7/75/Jb_NavmeshButtonDropVertices.jpg)](/wiki/File:Jb_NavmeshButtonDropVertices.jpg) **Drop Vertices:** Drops selected vertices to the ground.
- [![Jb NavmeshButtonEdgeRotate.jpg](/w/images/4/47/Jb_NavmeshButtonEdgeRotate.jpg)](/wiki/File:Jb_NavmeshButtonEdgeRotate.jpg) **Edge Rotate:** Rotates a selected edge. Useful for when you want to change the shape of a triangle or get rid of "spider webbing".
- [![Jb NavmeshButtonEditCoverforEdge.jpg](/w/images/d/d0/Jb_NavmeshButtonEditCoverforEdge.jpg)](/wiki/File:Jb_NavmeshButtonEditCoverforEdge.jpg) **Edit Cover for Edge:** Brings up the Edge Cover dialog only if the selected edge is on the edge of a navmesh. The dialog will not come up if the edge is found inside the navmesh because you cannot have cover on an internal edge.
- [![Jb NavmeshButtonMergeVertices.jpg](/w/images/6/64/Jb_NavmeshButtonMergeVertices.jpg)](/wiki/File:Jb_NavmeshButtonMergeVertices.jpg) **Merge Vertices:** Merges selected vertices.
- [![Jb NavmeshButtonToggleWater.jpg](/w/images/6/6f/Jb_NavmeshButtonToggleWater.jpg)](/wiki/File:Jb_NavmeshButtonToggleWater.jpg) **Toggle Water:** Select the triangles you want to set as water and press this icon. The triangles should change color.
- [![Jb NavmeshButtonTogglePreferred.jpg](/w/images/4/4b/Jb_NavmeshButtonTogglePreferred.jpg)](/wiki/File:Jb_NavmeshButtonTogglePreferred.jpg) **Toggle Preferred Pathing:** Select the triangles you want to set as preferred and press this icon. The triangles should change color.

(Note: The following three icons are only active when navmeshing a base object, otherwise they're grayed out)

- [![Jb NavmeshButtonNegativeBox.jpg](/w/images/1/16/Jb_NavmeshButtonNegativeBox.jpg)](/wiki/File:Jb_NavmeshButtonNegativeBox.jpg) **Negative Box:** Creates a box primitive attached to the base object's navmesh and cuts navmesh.
- [![Jb NavmeshButtonNegativeSphere.jpg](/w/images/e/e0/Jb_NavmeshButtonNegativeSphere.jpg)](/wiki/File:Jb_NavmeshButtonNegativeSphere.jpg) **Negative Sphere:** Creates a sphere primitive attached to the base object's navmesh and cuts navmesh.
- [![Jb NavmeshButtonNegativePlane.jpg](/w/images/7/70/Jb_NavmeshButtonNegativePlane.jpg)](/wiki/File:Jb_NavmeshButtonNegativePlane.jpg) **Negative Plane:** Creates a plane attached to the base object's navmesh and cuts navmesh.

