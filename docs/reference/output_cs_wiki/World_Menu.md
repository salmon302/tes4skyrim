---
id: world-menu
title: World Menu
source_url: https://ck.uesp.net/wiki/World_Menu
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Overview
  anchor: '#overview'
- level: 2
  title: Worldspaces
  anchor: '#worldspaces'
- level: 2
  title: Regions
  anchor: '#regions'
- level: 2
  title: Cells
  anchor: '#cells'
- level: 2
  title: World LOD
  anchor: '#world-lod'
- level: 2
  title: World Testing and Reports
  anchor: '#world-testing-and-reports'
- level: 2
  title: View Render Test Failures
  anchor: '#view-render-test-failures'
- level: 2
  title: View Betacomment Data
  anchor: '#view-betacomment-data'
- level: 2
  title: Run Havok Sim
  anchor: '#run-havok-sim'
- level: 2
  title: Update Lighting and Effects
  anchor: '#update-lighting-and-effects'
- level: 2
  title: Landscape Editing
  anchor: '#landscape-editing'
- level: 2
  title: Object Palette Editing
  anchor: '#object-palette-editing'
- level: 2
  title: Heightmap Editing
  anchor: '#heightmap-editing'
- level: 2
  title: Create Local Maps
  anchor: '#create-local-maps'
- level: 2
  title: Validate Room/Portal Alignment
  anchor: '#validate-room-portal-alignment'
- level: 2
  title: Align Tangent space at NIF intersection
  anchor: '#align-tangent-space-at-nif-intersection'
- level: 2
  title: Generate LOS
  anchor: '#generate-los'
- level: 2
  title: Generate Max Height Data for Current Cell
  anchor: '#generate-max-height-data-for-current-cell'
- level: 2
  title: Generate Max Height Data for World
  anchor: '#generate-max-height-data-for-world'
- level: 2
  title: Generate Max Height Data for ALL Worlds
  anchor: '#generate-max-height-data-for-all-worlds'
outbound_links:
- target_id: world-spaces
  text: World Spaces
- target_id: encounter-zone
  text: Encounter Zone
- target_id: location
  text: Location
- target_id: update-lighting-and-effects
  text: Update Lighting and Effects
- target_id: heightmap-editing
  text: Heightmap Editing
- target_id: create-local-maps
  text: Create Local Maps
---

|  |  |
| --- | --- |
| [200px Alert image.png](/wiki/File:200px_Alert_image.png) | **TAKE NOTICE!** This article has been flagged as incomplete or inaccurate. Take any information here with a grain of salt. Help out! If you have the knowledge needed, please edit this article so we can remove the Incomplete flag. |

## Overview

[![World Menu](/w/images/8/88/WorldMenu.jpg)](/wiki/File:WorldMenu.jpg)

The World menu is located in the upper left hand corner of the main Construction Set window and is used for managing various types of data associated with worldspaces used in the game.

## Worldspaces

Main Article: [[world-spaces|World Spaces]]

[![WorldSpace Window](/w/images/e/e1/WorldspaceWindow.jpg)](/wiki/File:WorldspaceWindow.jpg)

- **Name:** Editor ID of the worldspace
- **Parent Worldspace:** If you select NONE, the worldspace will have its own, editable landscape. Otherwise, this worldspace will use the landscape of its parent.
- **Use Sky Cell:**

**Sharable Data -**  The following fields are only available if this worldspace has no Parent.

- **Use LOD Data:** If checked, LOD Data is enabled for World Space
  - **LOD Water Height:** Elevation that LOD water appears
  - **LOD Water Type:** Editor ID of water type

- **Use Water Data:** If checked, specified IS data will be enabled for World Space
  - **Water:** Select the [WaterType](/wiki/WaterType) used in this worldspace.

- **Use Climate Data:** If checked, specified climate data will be enabled for World Space
  - **Climate:** Select the [Climate](/wiki/Climate) for this worldspace. ([ImageSpaces](/wiki/ImageSpace) are added to weather and applied through climates or regions.)

- **Use Land Data:** If checked, land data will be enabled for World Space
  - **Default Land Height:** Specifies land elevation value
  - **Default Water Height:** Specifies default water elevation value

- **Distant LOD Multiplier:**

**Use Map Data:** If you want a custom world map, select the DDS file here.

- **Map Image:**
- **Usable Dimensions:** Set the limits of the playable area of the worldspace (NW corner to SE corner).
- **Cell Coordinates:**

**World Map Offset Data**

- **Hide Map Markers:**
- **Cell X Offset:**
- **Cell Y Offset:**
- **Cell Z Offset:**
- **World Map Scale:**

- **Canopy Shadow:** Unused
- **Water Environment Map:** Allows for the selection of a texture to be used as water reflection in a worldspace without a sky enabled

- **No LOD Water:** Disable LOD water (for worldspaces where there is no water or where the view is restricted)
- **No Landscape:**
- **No Sky:**
- **No Grass:**
- **Can't Fast Travel From Here:** No Fast Travel from this worldspace
- **Can't Wait:** No waiting in this worldspace

- **Music:** Default [Music Type](/wiki/Music_Type) used in this worldspace
- **Encounter Zone:** Specify an [[encounter-zone|Encounter Zone]] for the entire worldspace
- **Location:** Specify a [[location|Location]] for the entire worldspace
- **Interior Lighting:** Choose an interior [Lighting Template](/wiki/Lighting_Template) for this worldspace

- **HD LOD Diffuse:** Sets the diffuse texture used by level 0 LOD mountains. In most worldspaces, this is linked to *\textures\landscape\mountains\mountainslab02.dds*, but it can be anything.
- **HD LOD Normal:** Sets the normal texture used by level 0 LOD mountains. In most worldspaces, this is linked to *\textures\landscape\mountains\mountainslab02\_n.dds*, but it can be anything.

- **Small World:** Mark this as a small worldspace (speeds up certain processing for small worldspaces)
- **Fixed Dimensions:**
- **Center Cell X/Y:**

- **Output Cell Ref Counts:** Generates a tab delimited text file with reference counts for the cells in this worldspace

## Regions

- [Regions](/wiki/Regions)

## Cells

- [Cells](/wiki/Category:Cells)

## World LOD

- [World LOD](/w/index.php?title=World_LOD&action=edit&redlink=1)
- Tutorial - [Creating a Custom Worldspace with LOD](/wiki/Creating_a_Custom_Worldspace_with_LOD)

Used for Generating LOD models for Worldspaces.

- **Meshes**
  - **Distant Terrain/Water**: Terrain generation now utilizes all processor cores, allowing for much faster mesh creation. This is a huge improvement over Fallout 3's GECK, as it would only use two cores and could take weeks to generate a single worldspace.
    - **Background**: Generates LOD using much less processing power, allowing you to continue using your computer without much lag. The downside is that it takes longer to generate meshes versus if you choose high priority.
    - **High Priority**: Generates LOD using quite a bit of processing power, which causes LOD generation to go by very quickly. I was able to generate a full world of terrain meshes (a 128x128 cell world) in under 16 minutes, a huge improvement over previous editors.
  - **Static Objects**:
  - **Trees**:

:   :   |  |  |
        | --- | --- |
        | [Achtung.png](/wiki/File:Achtung.png) | **Backup your plug-in before generating world LOD!** The Creation Kit will sometimes flatten a worldspace after generating terrain meshes and make a silent plug-in save without warning. This corruption is more prone to occur with very small worldspaces. Avoid this issue by creating a copy of the plug-in for LOD generation and add empty cells to small worlds through the Region Editor. |

- **Textures**
  - **Generate Diffuse Textures**:
  - **Generate Normal Textures**:
    - **Source Textures Only**:
    - **Source and compressed textures**:

- **Tools**
  - **Examine a mesh...**:
  - **Clear Scratch Files**:
  - **Export Terrain Mesh**:
  - **Re-Import Terrain Mesh**:

- **Debug**
  - **Build Specific Chunk**:

- **Stats**
  - **LOD Object Stats**:

- **Precompute Occlusion**
  - **From/To Cell**:
  - **Use Region**:
  - **Compute**:
  - **Batch precomputed occulsion**:

- **Generate**: generate LOD meshes for the world space with the selected settings

- **Disable Screen Saver**: Appears to simply disable the screensaver (and therefore sleep) functions of your computer by moving your mouse by tiny amounts. This can be useful when generating terrain meshes, as they can occasionally take a while.

## World Testing and Reports

- [World Testing and Reports](/w/index.php?title=Category:World_Testing&action=edit&redlink=1)

Brings up the World Testing sub-menu

[![World Testing Sub Menu](/w/images/0/0b/WorldTestingSubMenu.jpg)](/wiki/File:WorldTestingSubMenu.jpg)

- **Test Models:**
- **Test Icons/Textures:**
- **Test All Cells:**
- **Test Interior Cells:**
- **Output Model Size List:**

- **Update Distant LOD Data:**
- **Update Model Bounds:**
- **Update Model Texture Lists:**
- **Analyze Archive Data:**
- **Recalc Land Normals:**

- **Find Equipment with 100% condition rating:**
- **View all locks:**
- **View leveled actors by encounter zone:**
- **Validate water geometry:**
- **Output MapMarker Data:**

## View Render Test Failures

- [View Render Test Failures](/w/index.php?title=View_Render_Test_Failures&action=edit&redlink=1)

## View Betacomment Data

- [View Betacomment Data](/w/index.php?title=View_Betacomment_Data&action=edit&redlink=1)

## Run Havok Sim

Toggles Havok physics, lighting, and vfx simulation in the Render window.

Some notes and tips:

- If you want the lighting and vfx simulations, but not the physics simulation (because you don't want objects to accidentally settle, etc.), use [[update-lighting-and-effects|Update Lighting and Effects]] instead.
- The physics simulation will only run on the objects that are currently selected; everything else will be frozen.
- Objects marked 'Don't Havok Settle' on their reference will not be simulated.
- Actors marked 'Starts Dead' will be simulated (ragdoll).
  - If you Alt-Drag on a joint (such as a corpse's wrist), you can move that joint to fine-tune the position of the corpse. Note that the corpse will still re-settle in game, so you may not be able to achieve a very specific pose.

## Update Lighting and Effects

Toggles Havok lighting and vfx simulation only. Unlike Run Havok Sim, objects and actors will not settle while this mode is on.

## Landscape Editing

Used to edit the local landscape in the render window.

To access this window, use the "**H**" hotkey from the Render Window. Only useful in exterior cells.

- **Height**
  - **Edit Radius:** Controls size of your editing brush.
  - **Edit Falloff %:** Not used in current version.
  - **Flatten Vertices:** When checked; Brush will flatten terrain.
  - **Soften Vertices:** When checked; Brush will soften terrain variation.
  - **Show Edit Radius:** When checked; Brush Radius appears in the Render Window.
- **Texture**
  - **Texture List:** List of available Textures by ID and Filename
    To add or change textures, go the the Object Window. Textures are under Miscellaneous/Land Texture.
  - **Selected Texture:** Preview of Currently Selected Texture.
  - **Max Opacity:** Controls Strength of brush when painting texture.
  - **Applying Textures:** Right click on the terrain to apply the selected texture.
- **Vertex Color:**
  - **RGB:** Manual entry of Left/Right-click Shading colors.
  - **Select Color:** Select shading shading colors from palette menu.
  - **Rows of color Swatches**: Two rows of swatches to store custom colors.

## Object Palette Editing

Main article: [Object Palette Editing](/wiki/Object_Palette_Editing)

## Heightmap Editing

Allows for the selection of a Worldspace, which then opens the [[heightmap-editing|Heightmap Editing]] window.

## Create Local Maps

- [[create-local-maps|Create Local Maps]]

This allows you to export local maps from the Creation Kit. It is *not* used in creating the local maps seen in game (which are automatically generated based on level geometry), and cannot be used to import a map in place of the generated map.

The exported maps will be in .DDS format, and will be placed in your **[GAME\_DIRECTORY]\Data\Textures\Maps\** folder.

Tips:

- You can export multiple Interior Cells by using CTRL-Click or SHIFT-Click to select multiple entries in the list.
- When exporting a [Worldspace](/wiki/Worldspace), you can choose to export the entire Worldspace or just a range of cells.
  - Unless the area you are working on takes up almost the entire Worldspace, it is highly recommended that you deselect "All Cells" and instead enter the coordinates of your space, to avoid generating a large number of empty cells.

## Validate Room/Portal Alignment

- [Validate room/portal alignment](/w/index.php?title=Validate_room/portal_alignment&action=edit&redlink=1)

## Align Tangent space at NIF intersection

- [Align tangent space at NIF intersection](/w/index.php?title=Align_tangent_space_at_NIF_intersection&action=edit&redlink=1)

## Generate LOS

- [Generate LOS](/w/index.php?title=Generate_LOS&action=edit&redlink=1)

## Generate Max Height Data for Current Cell

- [Generate Max Height Data for Current Cell](/w/index.php?title=Generate_Max_Height_Data&action=edit&redlink=1)

## Generate Max Height Data for World

- [Generate Max Height Data for World](/w/index.php?title=Generate_Max_Height_Data&action=edit&redlink=1)

## Generate Max Height Data for ALL Worlds

- [Generate Max Height Data for ALL Worlds](/w/index.php?title=Generate_Max_Height_Data&action=edit&redlink=1)

