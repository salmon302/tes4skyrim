---
id: edit-menu
title: Edit Menu
source_url: https://ck.uesp.net/wiki/Edit_Menu
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Overview
  anchor: '#overview'
- level: 2
  title: Undo  (CTRL+Z)
  anchor: '#undo-ctrl-z'
- level: 2
  title: Redo (CTRL+Y)
  anchor: '#redo-ctrl-y'
- level: 2
  title: Cut Render (CTRL+X)
  anchor: '#cut-render-ctrl-x'
- level: 2
  title: Copy Render (CTRL+C)
  anchor: '#copy-render-ctrl-c'
- level: 2
  title: Paste Render (CTRL+V)
  anchor: '#paste-render-ctrl-v'
- level: 2
  title: Paste in Place (CTRL+SHIFT+V)
  anchor: '#paste-in-place-ctrl-shift-v'
- level: 2
  title: Duplicate (CTRL+D)
  anchor: '#duplicate-ctrl-d'
- level: 2
  title: Search & Replace (CTRL+F)
  anchor: '#search-replace-ctrl-f'
- level: 2
  title: Find Text
  anchor: '#find-text'
- level: 2
  title: Render Window Hotkeys
  anchor: '#render-window-hotkeys'
- level: 2
  title: Render Window Picking Preferences (/)
  anchor: '#render-window-picking-preferences'
outbound_links: []
---

|  |  |
| --- | --- |
| [200px Alert image.png](/wiki/File:200px_Alert_image.png) | **TAKE NOTICE!** This article has been flagged as incomplete or inaccurate. Take any information here with a grain of salt. Help out! If you have the knowledge needed, please edit this article so we can remove the Incomplete flag. |

## **Overview**

## Undo (CTRL+Z)

Negates the last action taken in the render window. For example, an object that had just been moved will be returned to its prior location.

## Redo (CTRL+Y)

Re-applies an action undone with the **Undo** action.

## Cut Render (CTRL+X)

Removes any selected references from the render window.

## Copy Render (CTRL+C)

Copies any currently selected references in the render window. Note that relative position and orientation will be maintained.

## Paste Render (CTRL+V)

Pastes any previously copied reference (or multiple references) into the render window at the cursor's current position. All references copied into the window will be selected.

## Paste in Place (CTRL+SHIFT+V)

Pastes in any selected reference(s) at the position of the initial location copied from.

## Duplicate (CTRL+D)

Create a new version of any currently selected references in the same location as the original. The newly created reference is immediately selected.

## Search & Replace (CTRL+F)

Brings up the Search and Replace window

- **Search for:** Drop-down listing all objects in the game. If a reference was selected in the render window, its base ID will be listed here.
- **Replace with:** The base object ID to replace the reference with. If a reference was selected in the render window, the next item in the list alphabetically will be listed here.

- **Current World Only:** Replace all objects in the currently loaded worldspace. Does not work in interiors.
- **Current Cell Only:** Replace all objects in the current cell.
- **Selection Only:** Only replace the current reference selected in the render window. Checked by default.

Note: Replaced references will retain any data attached.

## Find Text

Brings up the Text Search window.

- **Search Text:** The text to search for.
  - **Case-sensitive:** Whether to consider the case of the text.

Tabs below

## Render Window Hotkeys

Shows a listing of all render window commands and their associated hotkeys

## Render Window Picking Preferences (/)

Allows the user to select what types of objects can be picked in the render window.

