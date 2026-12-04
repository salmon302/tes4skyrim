---
id: getpcmiscstat
title: GetPCMiscStat
source_url: https://ck.uesp.net/wiki/GetPCMiscStat
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Description
  anchor: '#description'
- level: 2
  title: 'Syntax:'
  anchor: '#syntax'
- level: 2
  title: 'Example:'
  anchor: '#example'
- level: 2
  title: Notes
  anchor: '#notes'
- level: 4
  title: General
  anchor: '#general'
- level: 4
  title: Quest
  anchor: '#quest'
- level: 4
  title: Combat
  anchor: '#combat'
- level: 4
  title: Magic
  anchor: '#magic'
- level: 4
  title: Crafting
  anchor: '#crafting'
- level: 4
  title: Crime
  anchor: '#crime'
- level: 2
  title: See Also
  anchor: '#see-also'
- level: 2
  title: Papyrus Version
  anchor: '#papyrus-version'
outbound_links:
- target_id: modpcmiscstat
  text: ModPCMiscStat
- target_id: querystat-game
  text: Game.QueryStat
---

## Description

Returns value of misc stat for Player.

## Syntax:

```
GetPCMiscStat "MiscStat String ID"  ; returns the misc stat number
```

## Example:

```
GetPCMiscStat "Locks Picked"  ; returns number of locks the player has picked
```

Returns the specified player misc stat.

The misc stat string IDs can be found under General Stats off the Main Menu in game (example of misc stat strings: "Locks Picked", "People Killed", etc)

## Notes

Here are the different string ID's for the misc stats:

#### General

- Locations Discovered
- Dungeons Cleared
- Days passed
- Hours Slept
- Hours Waiting
- Standing Stones Found
- Gold Found
- Most Gold Carried
- Chests Looted
- Skill Increases
- Skill Books Read
- Food Eaten
- Training Sessions
- Books Read
- Horses Owned
- Houses Owned
- Stores Invested In
- Barters
- Persuasions
- Bribes
- Intimidations
- Diseases Contracted

#### Quest

- Quests Completed
- Misc Objectives Completed
- Main Quests Completed
- Side Quests Completed
- The Companions Quests Completed
- College of Winterhold Quests Completed
- Thieves' Guild Quests Completed
- The Dark Brotherhood Quests Completed
- Civil War Quests Completed
- Daedric Quests Completed
- Questlines Completed

#### Combat

- People Killed
- Animals Killed
- Creatures Killed
- Undead Killed
- Daedra Killed
- Automatons Killed
- Favorite Weapon
- Critical Strikes
- Sneak Attacks
- Backstabs
- Weapons Disarmed
- Brawls Won
- Bunnies Slaughtered

#### Magic

- Spells Learned
- Favorite Spell
- Favorite School
- Dragon Souls Collected
- Words Of Power Learned
- Words Of Power Unlocked
- Shouts Learned
- Shouts Unlocked
- Shouts Mastered
- Times Shouted
- Favorite Shout

#### Crafting

- Soul Gems Used
- Souls Trapped
- Magic Items Made
- Weapons Improved
- Weapons Made
- Armor Improved
- Armor Made
- Potions Mixed
- Potions Used
- Poisons Mixed
- Poisons Used
- Ingredients Harvested
- Ingredients Eaten
- Nirnroots Found
- Wings Plucked

#### Crime

- Total Lifetime Bounty
- Largest Bounty
- Locks Picked
- Pockets Picked
- Items Pickpocketed
- Times Jailed
- Days Jailed
- Fines Paid
- Jail Escapes
- Items Stolen
- Assaults
- Murders
- Horses Stolen
- Trespasses

## See Also

[[modpcmiscstat|ModPCMiscStat]]

## Papyrus Version

[[querystat-game|Game.QueryStat]]

