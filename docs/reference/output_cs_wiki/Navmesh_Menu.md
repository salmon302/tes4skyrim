---
id: navmesh-menu
title: Navmesh Menu
source_url: https://ck.uesp.net/wiki/Navmesh_Menu
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Overview
  anchor: '#overview'
- level: 2
  title: Generation
  anchor: '#generation'
- level: 2
  title: Auto Generate WorldSpace
  anchor: '#auto-generate-worldspace'
- level: 2
  title: Check Navmeshes
  anchor: '#check-navmeshes'
- level: 2
  title: Finalize Cell Navmeshes
  anchor: '#finalize-cell-navmeshes'
- level: 2
  title: Find Cover Edges
  anchor: '#find-cover-edges'
- level: 2
  title: Move Selection to Separate Navmesh
  anchor: '#move-selection-to-separate-navmesh'
- level: 2
  title: Navmesh Draw Mode
  anchor: '#navmesh-draw-mode'
- level: 2
  title: Draw Cover
  anchor: '#draw-cover'
- level: 2
  title: Clear Generated Cover
  anchor: '#clear-generated-cover'
- level: 2
  title: Clear Cover
  anchor: '#clear-cover'
- level: 2
  title: Remove Cell Navmeshes
  anchor: '#remove-cell-navmeshes'
- level: 2
  title: Check Worldspace Cells for Finalize
  anchor: '#check-worldspace-cells-for-finalize'
- level: 2
  title: Finalize Worldspace
  anchor: '#finalize-worldspace'
- level: 2
  title: Force Finalize Full Worldspace
  anchor: '#force-finalize-full-worldspace'
- level: 3
  title: Notes
  anchor: '#notes'
- level: 2
  title: Finalize All Interiors
  anchor: '#finalize-all-interiors'
- level: 2
  title: Force Finalize All Spaces
  anchor: '#force-finalize-all-spaces'
- level: 2
  title: Remove All Autogen Islands
  anchor: '#remove-all-autogen-islands'
- level: 2
  title: Set Cell Auto Generated
  anchor: '#set-cell-auto-generated'
- level: 2
  title: Audit Navmesh Report
  anchor: '#audit-navmesh-report'
- level: 2
  title: Normal Pathing Test
  anchor: '#normal-pathing-test'
- level: 2
  title: Cover Test
  anchor: '#cover-test'
- level: 2
  title: Dodge Test
  anchor: '#dodge-test'
- level: 2
  title: Flee Test
  anchor: '#flee-test'
- level: 2
  title: Hide Test
  anchor: '#hide-test'
- level: 2
  title: LOS Test
  anchor: '#los-test'
- level: 2
  title: ClosePoint Test
  anchor: '#closepoint-test'
- level: 2
  title: Safe Straight Line Test
  anchor: '#safe-straight-line-test'
- level: 2
  title: Navmesh Test Mode
  anchor: '#navmesh-test-mode'
- level: 2
  title: Update Obstacle Manager
  anchor: '#update-obstacle-manager'
- level: 2
  title: Select Triangle By Index
  anchor: '#select-triangle-by-index'
outbound_links: []
---

|  |  |
| --- | --- |
| [200px Alert image.png](/wiki/File:200px_Alert_image.png) | **TAKE NOTICE!** This article has been flagged as incomplete or inaccurate. Take any information here with a grain of salt. Help out! If you have the knowledge needed, please edit this article so we can remove the Incomplete flag. |

## Overview

## Generation

Options for automatically generating navmesh in a space. See details on the different methods on [this page](/wiki/Navmesh_Generation).

## Auto Generate WorldSpace

## Check Navmeshes

- This will run various checks to validate the Navmeshes in the current cell
- Simple things like bad normals and links will be fixed
- Problems will be written out to the warnings file
- For an example of how to use **Check Navmeshes** [click here](/wiki/Bethesda_Tutorial_Navmesh#Fixing_Navmesh_Errors)

## Finalize Cell Navmeshes

- **"CTRL+1"** is the hotkey for Finalize Cell Navmeshes.
- Will find portal doors in the given cell and attempt to add a portal edge from this door (may create and split triangles to accomplish this).
- Will also load and attempt the to do the same to the cell that the door connects to.

The Finalize Cell Navmeshes command will also do the the following for exterior cells:

- Links edges that are close to the edge of a cell with triangles that are close to it.
- Will split edges and move slightly to try and create better connections.
- Edges and vertices are duplicate and in both cells.

## Find Cover Edges

- Automated utility to find useable cover in the given cell.
- Can split edges to handle cases where cover heights change significantly along an edge.
- Currently does not save/respect finalized edge information in the cell. To fix this run [Finalize Cell NavMeshes](/w/index.php?title=Finalize_Cell_NavMeshes&action=edit&redlink=1) to remake the needed portals after running the Find Cover Edges pass.
- For an example of how to find cover edges, [click here](/wiki/Bethesda_Tutorial_Navmesh#Create_Cover_Edges)

## Move Selection to Separate Navmesh

## Navmesh Draw Mode

## Draw Cover

## Clear Generated Cover

## Clear Cover

- Deletes/Clears the cover of all navmeshes in an interior cell or loaded exterior cell.
- Note: **Clear Cover** will only clear cover that was not placed by hand.

## Remove Cell Navmeshes

- Removes all navmeshes in an interior. For exteriors, it will remove all navmeshes in whatever cell is loaded.
- This command is useful if you duplicated an interior cell and no longer need the navmesh.

## Check Worldspace Cells for Finalize

## Finalize Worldspace

## Force Finalize Full Worldspace

**Finalize Full WorldSpace** checks the NavMeshes of an exterior cell and all related cells. To use Finalize Full WorldSpace:

1. Load an exterior cell that will be the WorldSpace.
2. Click Finalize Full WorldSpace from the NavMesh drop-down menu.
3. All the cells in the WorldSpace will have their NavMeshes finalized.

### Notes

- This is **NOT** recommended unless the worldspace is:
  - Small
  - New - finalizing shared worldspaces such as those created by Bethesda or other modders can create plugin compatibility problems.
- NavMesh editing does not need to be turned on.
- Large WorldSpaces will take a long time to save.

## Finalize All Interiors

## Force Finalize All Spaces

## Remove All Autogen Islands

## Set Cell Auto Generated

## Audit Navmesh Report

## Normal Pathing Test

## Cover Test

## Dodge Test

## Flee Test

## Hide Test

## LOS Test

Test mode for Search Behavior. To use, select [LOS Test](/w/index.php?title=LOS_Test&action=edit&redlink=1) from NavMesh menu, right click on a point to set a start for the search, then right click a second point to set a destination (where you think what you’re searching for is); it will then draw triangles green or red based on visibility (green triangles are seen from the start location, red are not) and will build a path to the best unseen location. Used for combat to search for enemies.

## ClosePoint Test

## Safe Straight Line Test

## Navmesh Test Mode

## Update Obstacle Manager

## Select Triangle By Index

