---
id: reference
title: Reference
source_url: https://ck.uesp.net/wiki/Reference
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 1
  title: Reference Data
  anchor: '#reference-data'
- level: 2
  title: Common Data
  anchor: '#common-data'
- level: 2
  title: Reference Data Tabs
  anchor: '#reference-data-tabs'
- level: 3
  title: 3D Data
  anchor: '#3d-data'
- level: 3
  title: Patrol Data
  anchor: '#patrol-data'
- level: 3
  title: Teleport
  anchor: '#teleport'
- level: 3
  title: Lock
  anchor: '#lock'
- level: 3
  title: Persist Location
  anchor: '#persist-location'
- level: 3
  title: Ownership
  anchor: '#ownership'
- level: 3
  title: Leveled Actor
  anchor: '#leveled-actor'
- level: 3
  title: Extra
  anchor: '#extra'
- level: 3
  title: Reflected By
  anchor: '#reflected-by'
- level: 3
  title: Linked Ref
  anchor: '#linked-ref'
- level: 3
  title: Activate Parents
  anchor: '#activate-parents'
- level: 3
  title: Enable Parent
  anchor: '#enable-parent'
- level: 3
  title: Emittance
  anchor: '#emittance'
- level: 3
  title: Multibound
  anchor: '#multibound'
- level: 3
  title: Bound Data
  anchor: '#bound-data'
- level: 3
  title: Navmesh Import Option
  anchor: '#navmesh-import-option'
- level: 3
  title: Attach Ref
  anchor: '#attach-ref'
- level: 3
  title: Location Ref Type
  anchor: '#location-ref-type'
- level: 3
  title: Scripts
  anchor: '#scripts'
outbound_links:
- target_id: render-window
  text: Render Window
- target_id: object-window
  text: Object Window
- target_id: actor
  text: Actors
- target_id: actor-script
  text: Actor Scripts
- target_id: cell-view-window
  text: Cell View Window
- target_id: encounter-zone
  text: Encounter Zone
- target_id: patrol-procedure
  text: patrolling actor
- target_id: location
  text: Location
- target_id: glossary
  text: Persistent
- target_id: sandbox-procedure
  text: sandboxing
---

A reference is an instance of an [Base Object](/wiki/Base_Object). Usually, this means that the object has been placed in the [[render-window|Render Window]], although references can also be created at runtime by scripts (for example, the [PlaceAtMe()](/wiki/PlaceAtMe_-_ObjectReference) function) or by other game systems (for example, many spells create [Explosions](/wiki/Explosion)).

Each base object can have multiple references (the count of references is displayed in the [[object-window|Object Window]]). If any of the properties of a base object are changed in the [[object-window|Object Window]], all its references are also changed in-game. However, references also hold some data that is unique to the reference. The simplest example is the reference's position: it's unique for each reference, and is not stored with the base object's data in the Object Window.

If you double-click on an object in the Render Window, you will see its reference data. Different types of objects have different reference data on their references. Different references of the same object can be set differently.

All References are treated as [ObjectReference Scripts](/wiki/ObjectReference_Script). References can also be cast to their specific subtype, so references of [[actor|Actors]] are ***also*** [[actor-script|Actor Scripts]].

# Reference Data

## Common Data

- **Reference Editor ID:** An optional text name that makes it easier to refer to this object in scripts and from other places in the editor. If a name is assigned to this reference, it will appear with this name in the [[cell-view-window|Cell View Window]].
- **Base Object:** The base object that this reference points to can be changed by clicking "Edit Base".
- **Encounter Zone:** The [[encounter-zone|Encounter Zone]] is this reference is attached to. If an encounter zone is not explicitly specified, the object will inherit the Encounter Zone of its [Cell](/wiki/Cell), if any. The Encounter Zone is primarily used by [Leveled Lists](/wiki/Category:Leveled_Lists) in determining the strength of their creatures or objects.
- **Turn Off Fire:** Not used in Skyrim. Functionality may not be supported.
- **No AI Acquire:** AI will not attempt to pick up containers or objects marked with this flag.
- **Initially Disabled:** The reference starts [disabled](/wiki/Disabled) ("not there") and must be [enabled](/wiki/Enabled) through script or game events before it will appear.
- **Hidden From Local Map:**The reference will not be displayed on the local map.
- **Inaccessible:** Only available for [Doors](/wiki/Door). If checked, the door will be inoperable and will show "Inaccessible" when rolled over. This overrides any lock level setting on the door.
- **Open by Default:** For [Doors](/wiki/Door) and [Containers](/wiki/Container), if checked, the door or object will begin in the open state.
- **Motion Blur:** Not used in Skyrim. Functionality may not be supported.
- **High Priority LOD:** (?) Brings reference to the front of the LOD loading hierarchy. Object will fade out last and fade in first.
- **Starts Dead:** For actors, a corpse is placed instead
- **Respawns:** If unchecked (when possible) this object will not respawn even if the cell it is in should do so.
- **Reflected by Auto Water:** Toggles whether the endless water plane in exterior cells reflects the reference. This was not used in Skyrim. Functionality
- **Ignored by Sandbox:** Check this box to prevent [Sandboxing](/wiki/Sandbox_Package) NPCs from attempting to use this reference. Useful for furniture and idle markers.
- **Is Full LOD:** Reference will not fade from a distance. Good to apply to very large objects or lighting where fading out would feel obvious and awkward. Warning: Can impact performance if over-used.
- **Don't Havok Settle:** This object, if havokable, doesn't initially settle itself when the cell is finished loading. Note that if any objects near the object settle, this object will settle regardless of this flag. (For Arrows in targets, etc...)

## Reference Data Tabs

### 3D Data

The X, Y, and Z position and rotation values are displayed and can be directly edited. The scale of the reference relative to the base object can be adjusted as well. Note that objects cannot be scaled up more than 10x, or down by more than 100x.

- **Test Radius:** Entering a value in this field will cause a radius to be displayed around the reference in the Render Window. This is useful when trying to estimate distances for packages and scripts. Set this field back to 0 to remove the radius.

### Patrol Data

Only available on [Idle Markers](/wiki/Idle_Markers) and [Furniture](/wiki/Furniture). Allows you to specify how long a [patrolling actor](/wiki/Patrol_(Procedure)) stays at this patrol point, and a dialogue topic to say when they arrive.

The **Result Script** field is no longer used.

### Teleport

Available on [Doors](/wiki/Door), this field allows you to link one door reference to another door reference anywhere in the world. All teleport links are bidirectional; the other door reference is automatically set to point back to this door. Setting a teleport also creates a yellow teleport marker at each door. This is where [Actors](/wiki/Category:Actor) passing through the door will appear.

- **No Alarm:** This checkbox was added with version 1.6.89 of the Creation Kit. It's purpose is currently unknown.

### Lock

Any References to [Door](/wiki/Door) or [Container](/wiki/Container) objects may specify if they are locked, the difficulty of the lock, and optionally any [Keys](/wiki/Key) required for the lock.

| Lock Level | Skill to Pick Lock |
| --- | --- |
| Novice | 1 |
| Apprentice | 25 |
| Adept | 50 |
| Expert | 75 |
| Master | 100 |
| Requires Key | N/A |

Leveled Locks are not normally used in Skyrim. A leveled lock starts with the specified lock level when the player is level one, and becomes harder as the player's level increases.

### Persist Location

For [Actors](/wiki/Category:Actor), as long as the player is in this [[location|Location]], the object will be [[glossary#Persistent|Persistent]].

If this is not set, Unique Actor [aliases](/wiki/Alias) may not fill correctly. Should be set to the Location where the actor resides.

### Ownership

The [Actor](/wiki/Category:Actor) or [Faction](/wiki/Faction) that owns the object. If the object is owned by a Faction, you can also specify a minimum rank in the Faction needed for someone to own the object, although Skyrim's Factions do not use the rank system.

The effects of ownership vary depending on the base form's type:

- If an [activator](/wiki/Activator) is owned (and not by the player), then the player will be committing a crime if they use it. The vanilla game uses this for the Business Ledger activators that the player has to interact with as part of the Thieves Guild quest "The Numbers Job:" while the quest is running, a reference alias script will [send a "steal alarm"](/wiki/SendStealAlarm_-_ObjectReference) whenever the ledger is activated; but even when the quest isn't running, interacting with a ledger can incur a bounty purely as a result of hardcoded ownership behaviors.

- If a bed is owned (and not by the player), then whether the player is capable of sleeping on that bed will depend on who owns the bed's containing cell. If any of the cell's owners are alive, or if the cell *has* no owners, then any owned beds in that cell are unusable by the player — even if all of the bed's owners are dead, and even if there's no overlap between the bed's owners and the cell's owners. Additionally, the player gains the Well Rested bonus for sleeping in a bed that they own (including temporarily owned beds, such as those in rented inn rooms).

- If a [container](/wiki/Container) has an owner, then that owner is the default owner of any of the items inside.

- If a [door](/wiki/Door) is owned (and not by the player), then the player will be committing a crime if they pick its lock.

- If an [idle marker](/wiki/IdleMarker) has an owner, then only that owner will be able to use the marker. This is presumably meant to prevent [sandboxing](/wiki/Sandbox_(Procedure)) NPCs from using the idle marker; for example, "sweep the floor" markers in Haelga's Bunkhouse are owned by staff, presumably so that tenants and player followers don't start sweeping the floor.

- If an item is owned (and not by the player), then the player will be committing a crime if they pick it up.

If no owner is specified, then containers and items inherit ownership from their parent cell.

### Leveled Actor

This tab only appears for references that are [Actors](/wiki/Category:Actor) templated (directly or indirectly) to a [LeveledCharacter List](/wiki/LeveledCharacter). Note again that LeveledCharacters cannot be placed into the world directly.

This tab allows you to set the relative difficulty of this particular Actor. In conjunction with the [LeveledCharacter List](/wiki/LeveledCharacter) and the [Cell's](/wiki/Cell) [[encounter-zone|Encounter Zone]], this determines the actual level of the creature that will be produced. See [the LeveledCharacter page](/wiki/LeveledCharacter#Leveled_Character_References) for more details.

### Extra

A collection of miscellaneous values used by a wide variety of object types.

- **Count:** The number of objects represented by the reference. Like when the player drops multiple items of the same type, only one physical object will be shown in the world.
  - As a special case, note that if you have an [Arrow](/wiki/Ammo) reference, and specify a count greater than one, a quiver will appear to contain the arrows. The quiver is not an independent object, and this is the only way in which it can be created.
- **Health:** Not used.
- **Charge:** For enchanted [Weapons](/wiki/Weapons), the amount of Charge they begin with. If not specified, the object will begin fully charged.
- **Time left:** Not used.
- **Alpha cutoff:** For some objects, a numeric value used to determine how much of the object should be shown or hidden. This value is most often used for banners and carpets, allowing them to appear more or less tattered.
- **Time left:** Not used.
- **Soul:** Not used.
- **Radiation:** Not used.
- **Radius:** For [Map Markers](/wiki/Markers), the radius around the marker at which the player discovers the location. Represented in the [[render-window|Render Window]] by a yellow circle.
- **Head-Tracking Weight:** Not used.
- **Favor Cost:** Not used.
- **Horse:** For [Actors](/wiki/Category:Actor), allows you to select the Horse this Actor will ride.
- **Sky Marker:** For [XMarkerHeadings](/wiki/Markers), flags this marker as a point in the air that can be used in a Dragon's flight path.

### Reflected By

Not used.

### Linked Ref

References can be connected to other references through a system of Linked Refs. Linked Refs can be 'named' (assigned an identifying keyword) or 'unnamed' (the default; effectively, they use the NONE keyword). Each Reference can have only one Linked Ref per keyword.

Chains of linked references are commonly used to set up patrols (see [Patrol Package](/wiki/Patrol_(Procedure))). They can also be useful for scripted purposes (see [GetLinkedRef](/wiki/GetLinkedRef)).

### Activate Parents

A reference can be set up to have one or more Activate Parents. These are references which will "pass on" an activation event to this reference when they are activated.

- **Delay:** The number of seconds to wait after the parent's activation before activating this reference.
- **Parent Activate Only:** If this is checked, this reference can ONLY be activated by an Activate Parent- direct activation (e.g. by the player) will not be possible. Scripts can always activate the object, regardless of this flag.
- Notes:
  - Containers appear to be bugged and cannot be activated through any activate parent.
  - For scripting purposes, this reference will be activated by the reference which acted as the activate parent, not the originally activating NPC.

### Enable Parent

A reference can have an Enable Parent reference, which is set in this tab. When the parent is [Enabled](/wiki/Enabled) or [Disabled](/wiki/Disabled), so are all of its children. If **Set Enable State to Opposite of Parent** is checked, then the reference will be enabled when the parent is disabled, and vice versa.

This can be useful in instances where you are enabling or disabling a larger number of objects at once: you can simply enable or disable the parent, and simplify your code considerably.

Note that references with an Enable Parent cannot be enabled or disabled independently of their parent, even through script. Their disable/enable state is always determined by their enable parent.

### Emittance

Rarely used, Emittance refers to the color emitted by an object, such as glow effects that need to look a certain color.

If the Emittance is set using the **Interior Light** dropdown, then the color will not change. However, if it it set with the **Exterior Light** dropdown, the Emittance will change in accordance with the daylight of the region chosen. This can be used to turn off/dim light sources at specific times of the day.

### Multibound

By default, objects will be rendered in the [Room Bound](/wiki/Room_Bounds_and_Portal_Basics) that contains their center point. This tab allows you to override this default and specify a Room Bound in which the object should be rendered instead. This is useful for especially large objects (such as water planes) and when portalling complex or organic environments.

### Bound Data

Only room markers have this category. Allows you to have a custom [imagespace](/wiki/ImageSpace) or [lighting template](/wiki/Lighting_Template) for the area covered by the room marker, independent of the cell's settings.

### Navmesh Import Option

Allows you to accept the [Navmesh Generation](/wiki/Navmesh_Generation) Import Option from the base object, or to override it for this reference. This option is only available for Activator, Container, Static Collection, Static, or Movable Static refs.

This option is bugged: the bits that it gets stored in overlap the ref's "Respawns" flag. If you set the per-ref Navmesh Import Option to anything other than Ground, or if you don't override it at all, then "Respawns" will be forcibly checked. Set the option to Ground and "Respawns" will be forcibly unchecked. Fortunately, the only forms that offer this option and can be thought of as respawning are Containers, and the UI disables the "Respawns" checkbox for Containers.

### Attach Ref

Allows you to synchronize the motion of this reference to another reference with a specifically created animation. The the attach ref needs some block in its nif called REF\_ATTACH\_NODE to enable this behavior.

Example: meshes\dungeons\ship\shiplarge01anim01.nif - because it has a block called REF\_ATTACH\_NODE, animated ships can have things attached to them to synchronize to their movement by default.

### Location Ref Type

Allows you to select a [LocRefType](/wiki/LocRefType) for this object.

### Scripts

Allows you to add, remove, or set the properties of [ObjectReference Scripts](/wiki/ObjectReference_Script) on this reference. See [Scripts](/wiki/Scripts) for user interface details.

