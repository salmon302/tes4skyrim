---
id: 9-mod-utilities
title: xEdit Mod Utilities
source_url: https://tes5edit.github.io/docs/9-mod-utilities.html
scraped_at: '2026-12-03T06:20:03Z'
breadcrumbs: []
headings:
- level: 1
  title: xEdit Mod Utilities
  anchor: '#xedit-mod-utilities'
- level: 2
  title: Contents...
  anchor: '#Contents'
- level: 2
  title: 9.1 - Overview
  anchor: '#Overview'
- level: 2
  title: 9.2 - Building Reachable Information
  anchor: '#BuildingReachableInformation'
- level: 2
  title: 9.3 - Changing and Adding References
  anchor: '#ChangingandAddingReferences'
- level: 2
  title: 9.4 - Marking Nodes as Modified
  anchor: '#MarkingNodesasModified'
- level: 2
  title: 9.5 - Copying and Replicating Idle Animations
  anchor: '#CopyingandReplicatingIdleAnimations'
- level: 2
  title: 9.6 - Applying Scripts Into
  anchor: '#ApplyingScriptsInto'
- level: 2
  title: 9.7 - Creating Start-Game Enabled Quest (SEQ) Files [TES5/SSE]
  anchor: '#CreatingStartGameEnabledQuestSEQFilesTES5SSE'
- level: 2
  title: 9.8 - Assets Manager
  anchor: '#AssetsManager'
- level: 2
  title: 9.9 - Deprecated xEdit Functions
  anchor: '#DeprecatedxEditFunctions'
- level: 3
  title: 9.9.1 - Manual Cleaning functions are deprecated
  anchor: '#ManualCleaningfunctionsaredeprecated'
- level: 2
  title: '9.10 - Apendix A: Caching Reference Information'
  anchor: '#ApendixACachingReferenceInformation'
outbound_links:
- target_id: 9-mod-utilities
  text: 9.1 Overview
- target_id: 2-overview
  text: Messages Tab
- target_id: 18-whatsnew
  text: Manual Cleaning functions are deprecated
- target_id: 7-mod-cleaning-and-error-checking
  text: Quick Auto Clean
- target_id: 8-managing-mod-files
  text: « Previous Page
- target_id: 10-fo3edit-faq
  text: Next Page »
---

# xEdit Mod Utilities

## Contents...

•  [9.1 Overview](#Overview)

•  [9.2 Building Reachable Information](#BuildingReachableInformation)

•  [9.3 Changing and Adding References](#ChangingandAddingReferences)

•  [9.4 Marking Nodes as Modified](#MarkingNodesasModified)

•  [9.5 Copying and Replicating Idle Animations](#CopyingandReplicatingIdleAnimations)

•  [9.6 Applying Scripts Into](#ApplyingScriptsInto)

•  [9.7 Creating Start-Game Enabled Quest (SEQ) Files [TES5/SSE]](#CreatingStartGameEnabledQuestSEQFilesTES5SSE)

•  [9.8 Assets Manager](#AssetsManager)

•  [9.9 Deprecated xEdit Functions](#DeprecatedxEditFunctions)

•  [9.9.1 Manual Cleaning functions are deprecated](#ManualCleaningfunctionsaredeprecated)

•  [9.10 Apendix A: Caching Reference Information](#ApendixACachingReferenceInformation)

## 9.1 - Overview

The mod utilities are a collection of functions that have been added to xEdit over the years for both Oblivion and Fallout3 that can aid mod authors in several areas. The next sections review these functions and describe how to utilize them.

## 9.2 - Building Reachable Information

For our example of building reference information, there are a couple of choices to consider; If you are trying to find All instances of that Thing, then load all of the mod files when loading xEdit. If however you are looking for instances of a Thing in a single mod-file, then you'll only want to load that mod-file instead of the entire list.

Some important notes about the "Build Reachable Info" function:

•  After you've run that function, you'll see that some records are displayed stricken-through. These records are considered to be "not reachable".

•  There are some limits to this. The "not reachable" classification is only true if you:

•  Start a new game with exactly the mods you've currently loaded.

•  Do not use the console in any way.

•  There are no [FOSE](http://fose.silverlock.org/) scripts involved that use some dirty tricks to get hold of a reference to something without that something showing up in the SCRO's of the script.

Also the meaning of "reachable" is sometimes a bit gray. For example; For Activator's, Statics, Weapons, Armor, and so on "reachable" means that the player character should be able to get somewhere from where he can see the object and/or somehow get it into his inventory. For Quests it means that the quest either starts enabled or that there is probably some way how it can become enabled or at least that somewhere the variables belonging to the quest script get accessed. For DIAL's and INFO's it means that it's probably possible to select the topic somewhere or hear the response somewhere. For CELL's and WRLD's it means that the player character is probably somehow able to enter it.

Start the action by Right-clicking in the open white-space of the Master/Plugin Selection window (A), which will present a small context menu. From this menu choose, "Select None" (B) to clear all check marks.

![image271](img/image271.jpg)

Then you can select just the [XFO](https://www.nexusmods.com/fallout3/mods/334) mod we want to load (A) and click, "OK" (B) to bring it up into xEdit as shown below:

![reachableloadmod](img/reachableloadmod.jpg)

![image273](img/image273.jpg)

Once loaded, Right-click on the mod to build reachable info for (A) to render the main context menu. Select, "Build reachable info" from the menu to run the function as shown below:

![image275](img/image275.jpg)

As with the [Build Reference Information](9-mod-utilities.md#BuildingReachableInformation) function, the build reach ability function may take some time to process all of the records depending on how many mods you are loading for the comparison. The status bar at the very top will give you indication of how far along the function is during parsing as shown below. The [Messages Tab](2-overview.md#MessageTab) shows the log-file output as it happens, and overall this function can take some time to complete:

Be aware that half-way through the process, the Elapsed Time clock on top will appear to stop, and xEdit will appear to be frozen or locked-up. In truth the Elapsed Clock only counts through half of the Build Reachable Info function, so be patient – the process will complete within a minute or two.

![image277](img/image277.jpg)

Once the Build Reachable Info function is complete, you will see the, "All done!" notice in the [Messages Tab](2-overview.md#MessageTab) (A) along with log file output. [Navigation Tree](2-overview.md#NavigationTree) shows all of the records in the mod with Green Text, Yellow Background (B) as shown below:

![image279](img/image279.jpg)

We're not quite done yet, next we need to apply a Filter to remove all records from the view except those that are considered, "Unreachable". To do this, Right-click on the mod in the [Navigation Tree](2-overview.md#NavigationTree) (A), and select, "Apply Filter" from the main context menu:

Once Apply Filter is selected, the main Filter window view will be presented as shown below, where you can apply the Reachable Info Filter.

![image281](img/image281.jpg)

The screenshot below illustrates the Reachable Info filter settings that you will need to set; this time just two, "by not reachable status" (A) and "only not reachable" (B). Then select, "Filter" (C) to apply the new filter settings as shown below:

![image283](img/image283.jpg)

This filter should not take very long to process, perhaps several seconds. Below an example is shown of the [Messages Tab](2-overview.md#MessageTab) output, indicating the result of the filter (B). You can also see the stricken-through records (A) that are not reachable by the player:

![image285](img/image285.jpg)

The final results of the Build Reachable Info function are shown in the screenshot below via the [View Tab](2-overview.md#ViewTab) (A) and [Navigation Tree](2-overview.md#NavigationTree) (C), where the stricken-through records are shown with horizontal lines through the text. These stricken-through records are those which are not considered, "Reachable" by the player-character in-game. You can click-open any of the record headings in the [Navigation Tree](2-overview.md#NavigationTree) to see the un-reachable records by category as shown in the screenshot below:

Note that in the FormLists you might see some things marked as unreachable which do technically have an effect on the player character. For example, the repair lists will show up as unreachable. The reason for that is that if the repair-list was marked as reachable, it would automatically mark all contained records as reachable. But that's not really right. Just because something can possibly be used to repair an object that the character has doesn't meant that this something can actually ever be acquired by the player. So really, for FormLists the reachable status doesn't mean much either way.

Outside of FormLists, there shouldn't be any false negatives (meaning something marked as unreachable which has an influence on the game). There can be false positives (something marked as reachable while it's not). e.g. it's possible for a CELL to be considered reachable even though the only way to get there is through a door which can only be opened with a key and the key is not reachable.

For an INFO record to be reachable even though non of the conditions attached to the responses could ever possible be true. Or the quest that the INFO belongs to will never be enabled. For any type of object could be reachable even though it's just used in a GetIsID check in some script (not in a CTDA, objects referenced from conditions never become reachable through that).

Overall, even with all these shortcomings and gray areas, if someone ends up being marked as not reachable, that's a very strong indication that the particular thing will not normally effect the game.

[Previous Section](#Overview)

## 9.3 - Changing and Adding References

One of the less-used features of xEdit allows you to actually insert to records (items, scripts, NPCs, etc) into a mod-file directly from xEdit. The GECK is of course the preferred method of adding new things to your mod, but in certain circumstances it is easier or simpler to add the thing directly to the file without the GECK. This function saw its most use just prior to the release of the GECK, when there was no tool to use for such purposes. Now with the GECK in play, there is less of a need for this capability, but it still exists in xEdit and is documented for cases in which you want to add references directly to the game.

![image287](img/image287.jpg)

In this section we feature [Martigen's](http://www.bethsoft.com/bgsforums/index.php?showuser=7327) [Marts Mutant Mod (MMM)](https://www.nexusmods.com/fallout3/mods/3211), which is one of the very best mods created for Fallout3. The screenshot below starts the action, in which we Right-click in open space somewhere in the Master/Plugin Selection window (A), then choose, "Select None" to un-check all of the entries. Now check-off the mod you want to change (C), and click, "OK" to load it into xEdit (D) as shown below:

![image289](img/image289.jpg)

Once loaded, the screenshot below shows you the expected results. Here we see that only [MMM](https://www.nexusmods.com/fallout3/mods/3211) is loaded (A), along with its Master file references. The [Messages Tab](2-overview.md#MessageTab) shows the outcome of the load, and any errors that may persist (B) as shown below:

![image283](img/image291.jpg)

With our mod loaded and on the operating table, it's time to start changing and added records! The first example below is of a reference change, in which we alter the Flags used on our test NPC, Lucky Harith (He is just THE man, so I had to feature him). The screenshot below illustrates the process:

We start by opening-up the [Navigation Tree](2-overview.md#NavigationTree) record tree for [MMM](https://www.nexusmods.com/fallout3/mods/3211) to the location where we want to change things (A), and choose Lucky Harith with a Left-Mouse Click (B). To edit a record, Right-click it's entry in the [View Tab](2-overview.md#ViewTab) (C) to render a small context menu, then select, "Edit" (D) to open the edit context menu as shown above.

![image293](img/image293.jpg)

The, "Edit Value" window will now be presented, allowing you to check/select any flags that you want Lucky Harith to have added to them. As we just can't let Lucky down, we'll give him an Essential flag so that he never dies! Check-mark the Essential flag row in the window (A) and select, "OK" to set the flagging (B) as shown:

![image295](img/image295.jpg)

Once OK is selected, you are taken back to the main View Tab where you can see the new flags set (A). Note that the Flagging is also now in Bold, indicating that they have been marked as changed and will thus be saved as shown below:

Also note that the reference Text (B) and the record entry (C) are also both in Bold Text, marking them as changed for saving. See how easy that was!?!

![image297](img/image297.jpg)

To add a new reference into a record, the process is very similar. Let's keep with Lucky Harith, and add some Rad-X to his inventory so that he's ready for everything! To do this, start by Left-Clicking the record you want to change (A) in the [Navigation Tree](2-overview.md#NavigationTree), then Right-click the row in the [View Tab](2-overview.md#ViewTab) adjacent to the type of record you want to add. In this case we're adding an item, so to the right of, "Items" in the [View Tab](2-overview.md#ViewTab) is where you want to Right-click (B). A small context window will render, select, "Add" (C) as shown:

![image299](img/image299.jpg)

Once you click, "Add", a new blank item entry will be added into the [View Tab](2-overview.md#ViewTab) (A) next to the item reference (B). Also note it shows with a Yellow background (A).

Initially all new items get added as a "NULL" (RefID 00000000) which is obviously not right. Once added you will need to change (Edit) the new item to turn it into the Rad-X item that we want to give to Lucky Harith.

![image301](img/image301.jpg)

To transform our new NULL item into Rad-X, we first Right-click on the new item (A) and click on which renders a small context menu. Select "Edit" (B) from the menu as shown:

![image303](img/image303.jpg)

This will pull-up a small, "Edit Value" window as shown below. Here you can input the FormID of the Rad-X item, which is, "00015168". Enter that into the value field (A) and click, "OK" to apply the value (B):

![image305](img/image305.jpg)

Once done, note below that our NULL item has magically turned into Rad-X! I bet Lucky Harith has never felt so safe! (B). Also note the text is in Bold, marking it for saving. You can also edit other values about the object as needed (such as count, etc) as shown:

![image307](img/image307.jpg)

The last thing we need to do is save our changes! You can do this via either selecting, "Alt-S" and/or close xEdit to render the, "Save changed files" window. Here you can select/check any mod you want to save (A), and click, "OK" to save the files (B) as shown in the screenshot below:

Note that different kinds of records will require different actions when adding new references, as scripts are different from items which are different from NPCs. You can take some time and explore the different types of additions as needed.

[Previous Section](#BuildingReachableInformation)

## 9.4 - Marking Nodes as Modified

This function is used by mod authors to mark certain records as having been modified, which means they will be saved when you press, "Alt-S" or exit xEdit. This is sometimes necessary when a mod author wants to force an update of a particular records or group of records to save even though xEdit registers to change. The process is one-step as shown in the screenshot below:

![image309](img/image309.jpg)

The screenshot below shows the results, in which the record that was Marked as Modified now has Bold text (A). This record will now be saved when you exit.

![image311](img/image311.jpg)

[Previous Section](#ChangingandAddingReferences)

## 9.5 - Copying and Replicating Idle Animations

Copying and Replicating Idle Animations is a specialized function that was written for [Martigen](http://www.bethsoft.com/bgsforums/index.php?showuser=7327) in support of [Marts Mutant Mod (MMM)](https://www.nexusmods.com/fallout3/mods/3211). What the function does is to copy a set of NPC idle animations from a list of available animations into an NPC. In this way, the process of creating new NPCs is dramatically improved and much less prone to errors when assigning idle animations. This process describes how that function works, and is clearly geared towards the mod author.

![image313](img/image313.jpg)

To start the action, launch xEdit and Right-click in open space somewhere in the window (A) to render a small context menu. Select, "Apply None" (B) from this menu to de-select everything. You can then Left-click the check box for just the mod you want to copy idle animations into (C), and then, "OK" to load it (D). As this function was written by [Elminster](https://www.nexusmods.com/newvegas/users/167469) for [Martigen](http://www.bethsoft.com/bgsforums/index.php?showuser=7327), we of course will feature [MMM](https://www.nexusmods.com/fallout3/mods/3211) in this section as shown below:

![image315](img/image315.jpg)

Once loaded xEdit presents the typical output as shown below, in which [MMM](https://www.nexusmods.com/fallout3/mods/3211) and its master file references are the only record-trees shown in the [Navigation Tree](2-overview.md#NavigationTree) (A):

![image317](img/image317.jpg)

Next we'll want top open [MMM](https://www.nexusmods.com/fallout3/mods/3211) up in the Left-Side Panel by Left-clicking on the record tree (A and B). This will expose the interior of the [MMM](https://www.nexusmods.com/fallout3/mods/3211) plugin, and allow you to select the NPC that you want to copy Idle Animations into (C). Right-click on this NPC (C) to render the main context menu, then select, "Copy Idle Animations into…" as shown:

![image319](img/image319.jpg)

You will be presented with the classic xEdit warning window, harkening doom upon the universe should you dare attempt to tamper with this mod file! Indeed, you should not change other people's mod files as a general rule. We are only changing [MMM](https://www.nexusmods.com/fallout3/mods/3211) for the purposes of this tutorial; just don't save it when you're done eh?

If you dare, select, "Yes I'm absolutely sure" to continue.

![image321](img/image321.jpg)

Next you will be presented with the, "Which Idles do you want to copy?" window, which offers the master selection of available idle animations that you can choose from. Do not ask me how to create these idle animations, as I do not know. You can ask [Martigen](http://www.bethsoft.com/bgsforums/index.php?showuser=7327) in the forums about this, but I recommend strong doses of Rad-X first or he may simply morph you into a night-ghoul for daring to bother him. Otherwise, take the wise choice and select one of the available groups of idle animations to copy (A) and the click, "OK" to load them into the buffer (B) as shown below:

![image323](img/image323.jpg)

You will now be presented with a series of small Edit Box windows, which are used to customize the naming of these idle animations and thus prevent duplicates. The first window asks for a new Model Prefix (A) – which allows you to specify a new model-name for these animations as shown below:

![image325](img/image325.jpg)

The next EditorID window allows you to Remove a portion of the current idle animations name in the new versions your creating (A). This is Optional, click "OK" either way.

![image327](img/image327.jpg)

The next EditorID Prefix window allows you to add a new unique name to the Beginning of each animation name (A). This you should use, pick something unique to your mod:

![image329](img/image329.jpg)

The last EditorID Suffix window allows you to add something to the End of each animation name (A), which again is Optional. Click, "OK" either way to finish:

![image331](img/image331.jpg)

Finally we reach the last step, in which a window is presented with the available loaded mod-files that you can copy these idle animations into. For the purposes of this demo we chose [MMM](https://www.nexusmods.com/fallout3/mods/3211)'s Master file (A), as shown in the screenshot below:

![image333](img/image333.jpg)

Selecting, "OK" (B) will execute the paste command and place the new idle animations into the mod file you specified. The screenshot below illustrates a typical result, in which both the File Header and Idle Animation record headings show with Bold text (indicating that they have changed and are thus marked as modified for saving):

Opening the Idle Animation record tree in the [Navigation Tree](2-overview.md#NavigationTree) (B) will reveal the newly-copied animations as shown below.

![image335](img/image335.jpg)

The output screenshots below illustrate both the [Navigation Tree](2-overview.md#NavigationTree) results (below) and the [View Tab](2-overview.md#ViewTab) output for each new animation (bottom). Note how each animation that was copied now carries the new Prefix, "Animations" (B) as well as the new Suffix, "mmm" (C) that we chose in the four EditorID windows.

![image337](img/image337.jpg)

Note below the details about each idle animation as shown in the [View Tab](2-overview.md#ViewTab) (B). Each animation includes many variables and details that would be time consuming and error-prone to do by hand. This Copy Idle Animations function automates the process.

![image339](img/image339.jpg)

The final step is to save our hard work! Either pressing, "Alt-S" or closing the xEdit program with present you with the Save changed files window as shown below. Simply ensure that the mod you worked on is checked (A), and press, "OK" to Save. (Don't try this at home kids!):

Note again that you should not be changing MMM or any other mod that you did not create. This function is purely for mod authors in creating their own mods which require many new NPCs, for which this function can automation part of the work.

[Previous Section](#MarkingNodesasModified)

## 9.6 - Applying Scripts Into

Download this: [Destruction V6-1 - A Destroyable Environments Mod by SP](https://www.nexusmods.com/fallout3/mods/1904)

It makes use of this function. If you have still questions about it afterward feel free to ask.

[Previous Section](#CopyingandReplicatingIdleAnimations)

## 9.7 - Creating Start-Game Enabled Quest (SEQ) Files [TES5/SSE]

As of version 1.7, Skyrim uses SEQ files in order to track Start-Game Enabled quests you've added, and possibly ones you've altered. These files are needed for your dialogue and scenes to work properly. To create one

•  Load your mod

•  Right-click on your mod from the left-side panel

•  In the pop-up menu choose "Other" / "Create SEQ File"

xEdit will automatically place the SEQ file into the SEQ folder for you.

Note: you may need to repeat this process after editing your Quest

[Previous Section](#ApplyingScriptsInto)

## 9.8 - Assets Manager

Allows you to check for used assets including textures, materials, etc. within meshes and copy assets used by a plugin to separate folder. You can also create a list of files in different formats including the CK assets list used for packaging files using from the CK.

Please keep in mind that the script checks only explicitly used assets defined in records. Implicitly used assets are not processed and you need to handle them yourself, for example:

•  voice files

•  facegen files

•  worldspace LOD files

•  animations \*.kf and behaviours \*.hkx

•  race models

![assetmanager-applyscript](img/assetmanager-applyscript.jpg)

![assetmanager-choosescript](img/assetmanager-choosescript.jpg)

![assetmanager-menu](img/assetmanager-menu.jpg)

[Previous Section](#CreatingStartGameEnabledQuestSEQFilesTES5SSE)

## 9.9 - Deprecated xEdit Functions

Sometimes options in the main context menu are considered Deprecated functions which should not be used for any reason.

•  Tree LOD has been removed in Fallout 4

### 9.9.1 - Manual Cleaning functions are deprecated

The following [Manual Cleaning functions are deprecated](18-whatsnew.md#ManualCleaningfunctionsaredeprecated) have been depreciated.

•  Apply Filter for Cleaning

•  Un-deleting and Disabling References (Depreciated)– This function is used to un-delete any references in a selected mod file that were deleted in a previous edit, and instead mark them as "disabled". That will ensure that no conflicts occur if another mod depends on the object being deleted, and setting it to "disabled" will ensure that the original intent of the mod author (to remove the object from the game) is true as the player will never see a disabled object. Replaced by [Quick Auto Clean](7-mod-cleaning-and-error-checking.md#DifferentwaystoactivateQuickAutoClean).

•  Removing "Identical to Master" Records (Depreciated)– This function will remove any record in a selected mod file that are identical to a record in the master files. This happens often when using the GECK, that some scripts or objects get marked as "modified" even though no changes were made. This bloats a mod file and makes it vulnerable to conflicts with other mods. Replaced by [Quick Auto Clean](7-mod-cleaning-and-error-checking.md#DifferentwaystoactivateQuickAutoClean).

[Previous Section](#AssetsManager)

## 9.10 - Apendix A: Caching Reference Information

Caching Reference Information is performed behind the scenes by xEdit. It finds all instances of a "Thing" in the game. Be it a script, NPC or a toilet. The Reference Information is used to show you all of the occurrences across all mod files loaded into xEdit.

For our example I selected Console01 [ACTI:000041F2] in the Navigation treeview. From the View treeview after selecting the "Referenced By" tab you can see all the uses of the "Thing" selected.

![cache-referenced-by](img/cache-referenced-by.jpg)

[Previous Section](#DeprecatedxEditFunctions)[« Previous Page](8-managing-mod-files.md)
[Next Page »](10-fo3edit-faq.md)

