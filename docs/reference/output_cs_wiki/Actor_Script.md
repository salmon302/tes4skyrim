---
id: actor-script
title: Actor Script
source_url: https://ck.uesp.net/wiki/Actor_Script
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings:
- level: 2
  title: Definition
  anchor: '#definition'
- level: 2
  title: Properties
  anchor: '#properties'
- level: 2
  title: Global Functions
  anchor: '#global-functions'
- level: 2
  title: Member Functions
  anchor: '#member-functions'
- level: 2
  title: Special Edition Exclusive Functions
  anchor: '#special-edition-exclusive-functions'
- level: 2
  title: SKSE Member Functions
  anchor: '#skse-member-functions'
- level: 2
  title: Events
  anchor: '#events'
- level: 2
  title: Special Edition Exclusive Events
  anchor: '#special-edition-exclusive-events'
- level: 2
  title: Notes
  anchor: '#notes'
outbound_links:
- target_id: actor
  text: actor
- target_id: getactorvalue-actor
  text: GetActorValue
- target_id: getactorvaluepercentage-actor
  text: GetActorValuePercentage
- target_id: getbaseactorvalue-actor
  text: GetBaseActorValue
- target_id: getequippeditemtype-actor
  text: GetEquippedItemType
- target_id: getequippedshout-actor
  text: GetEquippedShout
- target_id: getfactionrank-actor
  text: GetFactionRank
- target_id: getfactionreaction-actor
  text: GetFactionReaction
- target_id: getflyingstate-actor
  text: GetFlyingState
- target_id: gethighestrelationshiprank-actor
  text: GetHighestRelationshipRank
- target_id: getlevel-actor
  text: GetLevel
- target_id: getlightlevel-actor
  text: GetLightLevel
- target_id: getlowestrelationshiprank-actor
  text: GetLowestRelationshipRank
- target_id: getrelationshiprank-actor
  text: GetRelationshipRank
- target_id: getsitstate-actor
  text: GetSitState
- target_id: getsleepstate-actor
  text: GetSleepState
- target_id: haslos-actor
  text: HasLOS
- target_id: isalarmed-actor
  text: IsAlarmed
- target_id: isalerted-actor
  text: IsAlerted
- target_id: isdead-actor
  text: IsDead
- target_id: isdetectedby-actor
  text: IsDetectedBy
- target_id: isequipped-actor
  text: IsEquipped
- target_id: isflying-actor
  text: IsFlying
- target_id: isghost-actor
  text: IsGhost
- target_id: isinfaction-actor
  text: IsInFaction
- target_id: isonmount-actor
  text: IsOnMount
- target_id: setplayerteammate-actor
  text: SetPlayerTeammate
- target_id: getwarmthrating-actor
  text: GetWarmthRating
---

**Extends:** [ObjectReference Script](/wiki/ObjectReference_Script)

Script for the manipulation of [[actor|actor]] instances.

## Definition

```
ScriptName Actor extends ObjectReference
```

## Properties

None

## Global Functions

None

## Member Functions

**[AddPerk](/wiki/AddPerk_-_Actor)(Perk *akPerk*)**

- Adds the specified perk to this actor.

**Bool [AddShout](/wiki/AddShout_-_Actor)(Shout *akShout*)**

- Adds the specified shout to this actor.

**Bool [AddSpell](/wiki/AddSpell_-_Actor)(Spell *akSpell*, Bool *abVerbose*)**

- Adds the specified spell to this actor.

**[AddToFaction](/wiki/AddToFaction_-_Actor)(Faction *akFaction*)**

- Adds the actor to the specified faction at rank 0. If the Actor is already in the given faction, this function does nothing.

**[AllowBleedoutDialogue](/wiki/AllowBleedoutDialogue_-_Actor)(Bool *abCanTalk*)**

- Flags this actor as able to speak to the player when he is in bleed out and is essential down

**[AllowPCDialogue](/wiki/AllowPCDialogue_-_Actor)(Bool *abTalk*)**

- Enables or disables the player's ability to talk to this actor.

**[AttachAshPile](/wiki/AttachAshPile_-_Actor)(Form *akAshPileBase*)**

- Attaches an "ash pile" to this actor using the passed-in form (or leveled item list) as a base.

**Bool [CanFlyHere](/wiki/CanFlyHere_-_Actor)()**

- Can this actor fly here?

**[ClearArrested](/wiki/ClearArrested_-_Actor)()**

- Clears this actor's arrested state.

**[ClearExpressionOverride](/wiki/ClearExpressionOverride_-_Actor)()**

- Clears any expression override on this actor.

**[ClearExtraArrows](/wiki/ClearExtraArrows_-_Actor)()**

- Clears any arrow 3d on the actor.

**[ClearForcedLandingMarker](/wiki/ClearForcedLandingMarker_-_Actor)()**

- Clears any forced landing marker on this actor.

**[ClearKeepOffsetFromActor](/wiki/ClearKeepOffsetFromActor_-_Actor)()**

- Clears any keep offset from this actor.

**[ClearLookAt](/wiki/ClearLookAt_-_Actor)()**

- Clears this actor's script-forced look at target.

**[DamageActorValue](/wiki/DamageActorValue_-_Actor)(String *asValueName*, Float *afDamage*)**

- Damages the specified actor value by the specified amount.

**[DamageAV](/wiki/DamageActorValue_-_Actor)(String *asValueName*, Float *afDamage*)**

- Alias for DamageActorValue().

**Bool [Dismount](/wiki/Dismount_-_Actor)()**

- Forces the actor to dismount.

**[DispelAllSpells](/wiki/DispelAllSpells_-_Actor)()**

- Dispel all spell from this actor

**Bool [DispelSpell](/wiki/DispelSpell_-_Actor)(Spell *akSpell*)**

- Dispel a spell from this actor

**[DoCombatSpellApply](/wiki/DoCombatSpellApply_-_Actor)(Spell *akSpell*, ObjectReference *akTarget*)**

- Apply a spell to a target in combat

**[DrawWeapon](/wiki/DrawWeapon_-_Actor)()**

- Forces this actor to draw his weapon

**[EnableAI](/wiki/EnableAI_-_Actor)(Bool *abEnable*)**

- Enables or disables this actor's AI.

**[EndDeferredKill](/wiki/EndDeferredKill_-_Actor)()**

- Removes the actor from a Deferred Kill state.

**[EquipItem](/wiki/EquipItem_-_Actor)(Form *akItem*, Bool *abPreventRemoval*, Bool *abSilent*)**

- Equips the specified item on this actor.

**[EquipShout](/wiki/EquipShout_-_Actor)(Shout *akShout*)**

- Forces this actor to equip this shout.

**[EquipSpell](/wiki/EquipSpell_-_Actor)(Spell *akSpell*, Int *aiSource*)**

- Forces this actor to equip thes spell, in the specified source.

**[EvaluatePackage](/wiki/EvaluatePackage_-_Actor)()**

- Forces the AI to re-evaluate its package stack.

**[ForceActorValue](/wiki/ForceActorValue_-_Actor)(String *asValueName*, Float *afNewValue*)**

- Forces the specified actor value to the specified value.

**[ForceAV](/wiki/ForceActorValue_-_Actor)(String *asValueName*, Float *afNewValue*)**

- Alias for ForceActorValue().

**ActorBase [GetActorBase](/wiki/GetActorBase_-_Actor)()**

- Returns the base actor object for this actor.

**Float [[getactorvalue-actor|GetActorValue]](String *asValueName*)**

- Retrieves the specified actor value from the actor.

**Float [[getactorvaluepercentage-actor|GetActorValuePercentage]](String *asValueName*)**

- Retrieves the specified actor value from the actor as a percentage of its maximum value. (From 0 to 1)

**Float [[getactorvalue-actor|GetAV]](String *asValueName*)**

- Alias for GetActorValue().

**Float [[getactorvaluepercentage-actor|GetAVPercentage]](String *asValueName*)**

- Alias for GetActorValuePercentage().

**Float [[getbaseactorvalue-actor|GetBaseActorValue]](String *asValueName*)**

- Gets the base value of the specified actor value.

**Float [[getbaseactorvalue-actor|GetBaseAV]](String *asValueName*)**

- Alias for GetBaseActorValue().

**Int [GetBribeAmount](/wiki/GetBribeAmount_-_Actor)()**

- Returns the amount of gold required to bribe this actor.

**Faction [GetCrimeFaction](/wiki/GetCrimeFaction_-_Actor)()**

- Obtains this actor's crime faction.

**Int [GetCombatState](/wiki/GetCombatState_-_Actor)()**

- Obtains this actor's current combat state.

**Actor [GetCombatTarget](/wiki/GetCombatTarget_-_Actor)()**

- Obtains this actor's current combat target.

**Package [GetCurrentPackage](/wiki/GetCurrentPackage_-_Actor)()**

- Obtains the current package this actor's AI is running.

**Actor [GetDialogueTarget](/wiki/GetDialogueTarget_-_Actor)()**

- Obtains the actor's current dialogue target

**Int [[getequippeditemtype-actor|GetEquippedItemType]](Int *aiHand*)**

- Obtains the type of item equipped in the specified hand.

**Armor [GetEquippedShield](/wiki/GetEquippedShield_-_Actor)()**

- Obtains the currently equipped shield on this actor.

**Shout [[getequippedshout-actor|GetEquippedShout]]()**

- Obtains the currently equipped shout on this actor.

**Spell [GetEquippedSpell](/wiki/GetEquippedSpell_-_Actor)(Int *aiSource*)**

- Obtains the currently equipped spell in the specified source on this actor.

**Weapon [GetEquippedWeapon](/wiki/GetEquippedWeapon_-_Actor)(Bool *abLeftHand*)**

- Obtains the currently equipped weapon on this actor.

**Int [[getfactionrank-actor|GetFactionRank]](Faction *akFaction*)**

- Retrieves this actor's rank in the specified [faction](/wiki/Faction_Script).

**Int [[getfactionreaction-actor|GetFactionReaction]](Actor *akOther*)**

- Obtains this actor's faction-based reaction to the other actor.

**Int [[getflyingstate-actor|GetFlyingState]]()**

- Obtains this actor's current flying state.

**ObjectReference [GetForcedLandingMarker](/wiki/GetForcedLandingMarker_-_Actor)()**

- Obtains the landing marker the actor is forced to land at (if any).

**Int [GetGoldAmount](/wiki/GetGoldAmount_-_Actor)()**

- Gets the amount of gold this actor has on his person.

**Int [[gethighestrelationshiprank-actor|GetHighestRelationshipRank]]()**

- Gets this actor's highest relationship rank.

**Actor [GetKiller](/wiki/GetKiller_-_Actor)()**

- Gets this actor's killer. Returns None if this actor isn't dead.

**Int [[getlevel-actor|GetLevel]]()**

- Gets this actor's current level.

**ActorBase [GetLeveledActorBase](/wiki/GetLeveledActorBase_-_Actor)()**

- Returns a leveled actor's "temporary" base object.

**Float [[getlightlevel-actor|GetLightLevel]]()**

- Returns this actor's current light level.

**Int [[getlowestrelationshiprank-actor|GetLowestRelationshipRank]]()**

- Gets this actor's lowest relationship rank.

**Bool [GetNoBleedoutRecovery](/wiki/GetNoBleedoutRecovery_-_Actor)()**

- Gets whether this actor can recover from bleedout or not.

**Bool [GetPlayerControls](/wiki/GetPlayerControls_-_Actor)()**

- Queries whether this actor receives player input.

**Race [GetRace](/wiki/GetRace_-_Actor)()**

- Returns this actor's race.

**Int [[getrelationshiprank-actor|GetRelationshipRank]](Actor *akOther*)**

- Retrieves the relationship rank between this actor and another.

**Int [[getsitstate-actor|GetSitState]]()**

- Obtains this actor's sit state.

**Int [[getsleepstate-actor|GetSleepState]]()**

- Obtains this actor's sleep state.

**Float [GetVoiceRecoveryTime](/wiki/GetVoiceRecoveryTime_-_Actor)()**

- Gets the voice recovery time from the actor.

**Bool [HasAssociation](/wiki/HasAssociation_-_Actor)(AssociationType *akAssociation*, Actor *akOther*)**

- Returns whether this actor has the specified association with the other actor.

**Bool [HasFamilyRelationship](/wiki/HasFamilyRelationship_-_Actor)(Actor *akOther*)**

- Returns whether this actor has a family relationship with the other actor.

**Bool [[haslos-actor|HasLOS]](ObjectReference *akOther*)**

- Checks to see if this actor has line-of-sight to another. (Only the player can do a LOS check to a non-actor.)

**Bool [HasMagicEffect](/wiki/HasMagicEffect_-_Actor)(MagicEffect *akEffect*)**

- Checks to see if this actor is currently being affected by the given Magic Effect.

**Bool [HasMagicEffectWithKeyword](/wiki/HasMagicEffectWithKeyword_-_Actor)(Keyword *akKeyword*)**

- Checks to see if this actor is currently being affected by a Magic Effect with the given Keyword.

**Bool [HasParentRelationship](/wiki/HasParentRelationship_-_Actor)(Actor *akOther*)**

- Returns whether this actor has a parent relationship with the other actor.

**Bool [HasPerk](/wiki/HasPerk_-_Actor)(Perk *akPerk*)**

- Checks to see if this actor has the given Perk

**Bool [HasSpell](/wiki/HasSpell_-_Actor)(Form *akForm*)**

- Checks to see if this actor has the given Spell or Shout

**Bool [[isalarmed-actor|IsAlarmed]]()**

- Obtains whether this actor is alarmed or not.

**Bool [[isalerted-actor|IsAlerted]]()**

- Returns if this actor is [alerted](/wiki/Category:Detection#Definitions) or not.

**Bool [IsAllowedToFly](/wiki/IsAllowedToFly_-_Actor)()**

- Is this actor allowed to fly?

**Bool [IsArrested](/wiki/IsArrested_-_Actor)()**

- Returns whether this actor is currently arrested or not.

**Bool [IsArrestingTarget](/wiki/IsArrestingTarget_-_Actor)()**

- Is this actor currently arresting his target? Only valid on alerted guards.

**Bool [IsBeingRidden](/wiki/IsBeingRidden_-_Actor)()**

- Is this actor being ridden?

**Bool [IsBleedingOut](/wiki/IsBleedingOut_-_Actor)()**

- Is this actor currently bleeding out?

**Bool [IsBribed](/wiki/IsBribed_-_Actor)()**

- Gets if this actor has been bribed by the player.

**Bool [IsChild](/wiki/IsChild_-_Actor)()**

- Is this actor a child?

**Bool [IsCommandedActor](/wiki/IsCommandedActor_-_Actor)()**

- Is this actor commanded by another?

**Bool [[isdead-actor|IsDead]]()**

- Obtains whether this actor is dead or not.

**Bool [[isdetectedby-actor|IsDetectedBy]](Actor *akOther*)**

- Is this actor detected by the other one?

**Bool [IsDoingFavor](/wiki/IsDoingFavor_-_Actor)()**

- Is this actor currently flagged as doing a favor for the player?

**Bool [[isequipped-actor|IsEquipped]](Form *akItem*)**

- Is the specified object equipped on this actor?

**Bool [IsEssential](/wiki/IsEssential_-_Actor)()**

- Is this actor essential?

**Bool [[isflying-actor|IsFlying]]()**

- Is this actor currently flying?

**Bool [[isghost-actor|IsGhost]]()**

- Is this actor flagged as a ghost?

**Bool [IsGuard](/wiki/IsGuard_-_Actor)()**

- Obtains whether this actor is a guard or not.

**Bool [IsHostileToActor-](/wiki/IsHostileToActor-_Actor)(Actor *akActor*)**

- Is this actor hostile to another actor?

**Bool [IsInCombat](/wiki/IsInCombat_-_Actor)()**

- Obtains whether this actor is in combat or not.

**Bool [[isinfaction-actor|IsInFaction]](Faction *akFaction*)**

- Returns whether this actor is in the specified faction.

**Bool [IsInKillMove](/wiki/IsInKillMove_-_Actor)()**

- Returns whether this actor is in a kill move or not.

**Bool [IsIntimidated](/wiki/IsIntimidated_-_Actor)()**

- Gets if this actor has been intimidated by the player.

**Bool [[isonmount-actor|IsOnMount]]()**

- Is the actor on a mount?

**Bool [IsPlayersLastRiddenHorse](/wiki/IsPlayersLastRiddenHorse_-_Actor)()**

- Returns whether this actor is the horse the player last rode.

**Bool [IsPlayerTeammate](/wiki/IsPlayerTeammate_-_Actor)()**

- Returns whether this actor is currently a teammate of the player.

**Bool [IsRunning](/wiki/IsRunning_-_Actor)()**

- Returns whether this actor is current running.

**Bool [IsSneaking](/wiki/IsSneaking_-_Actor)()**

- Is this actor currently sneaking?

**Bool [IsSprinting](/wiki/IsSprinting_-_Actor)()**

- Is this actor currently sprinting?

**Bool [IsTrespassing](/wiki/IsTrespassing_-_Actor)()**

- Returns whether this actor is currently trespassing or not.

**Bool [IsUnconscious](/wiki/IsUnconscious_-_Actor)()**

- Is this actor currently unconscious?

**Bool [IsWeaponDrawn](/wiki/IsWeaponDrawn_-_Actor)()**

- Does this actor have his equipped weapon and/or magic spell drawn?

**[KeepOffsetFromActor](/wiki/KeepOffsetFromActor_-_Actor)(Actor *arTarget*, Float *afOffsetX*, Float *afOffsetY*, Float *afOffsetZ*, Float *afOffsetAngleX*, Float *afOffsetAngleY*, Float *afOffsetAngleZ*, Float *afCatchUpRadius*, Float *afFollowRadius*)**

- Makes the actor switch to a state where it will try to keep a given offset from another actor

**[Kill](/wiki/Kill_-_Actor)(Actor *akKiller*)**

- Kills this actor with the specified actor as the guilty party.

**[KillEssential](/wiki/KillEssential_-_Actor)(Actor *akKiller*)**

- Kills this actor, even if he is essential.

**[KillSilent](/wiki/KillSilent_-_Actor)(Actor *akKiller*)**

- Kills this actor without a kill event with the killer being the guilty party

**[MakePlayerFriend](/wiki/MakePlayerFriend_-_Actor)()**

- Makes the actor a friend of the player.

**[ModActorValue](/wiki/ModActorValue_-_Actor)(String *asValueName*, Float *afAmount*)**

- Modifies the specified actor value by the specified amount.

**[ModAV](/wiki/ModActorValue_-_Actor)(String *asValueName*, Float *afAmount*)**

- Alias for ModActorValue]]().

**[ModFactionRank](/wiki/ModFactionRank_-_Actor)(Faction *akFaction*, Int *aiMod*)**

- Modifies this actor's rank in the specified faction.

**[MoveToPackageLocation](/wiki/MoveToPackageLocation_-_Actor)()**

- Pops this actor to the initial location for its current package.

**[OpenInventory](/wiki/OpenInventory_-_Actor)(Bool *abForceOpen*)**

- Opens this actor's inventory as if you were pick-pocketing them.

**Bool [PathToReference](/wiki/PathToReference_-_Actor)(ObjectReference *aTarget*, Float *afWalkRunPercent*)**

- Makes the actor path to the target reference at the speed given by afWalkRunercent.

**Bool [PlayIdle](/wiki/PlayIdle_-_Actor)(Idle *akIdle*)**

- Plays the passed idle on this actor.

**Bool [PlayIdleWithTarget](/wiki/PlayIdleWithTarget_-_Actor)(Idle *akIdle*, ObjectReference *akTarget*)**

- Plays the passed idle on this actor, overriding the actor's current target with the one given.

**[PlaySubGraphAnimation-](/wiki/PlaySubGraphAnimation-_Actor)(String *asEventName*)**

- Sends the event passed to the actor's sub graphs.

**[RemoveFromFaction](/wiki/RemoveFromFaction_-_Actor)(Faction *akFaction*)**

- Removes this actor from the specified faction.

**[RemoveFromAllFactions](/wiki/RemoveFromAllFactions_-_Actor)()**

- Removes this actor from all factions they are associated with.

**[RemovePerk](/wiki/RemovePerk_-_Actor)(Perk *akPerk*)**

- Removes the specified perk from this actor.

**Bool [RemoveShout](/wiki/RemoveShout_-_Actor)(Shout *akShout*)**

- Removes the specified shout from this actor.

**Bool [RemoveSpell](/wiki/RemoveSpell_-_Actor)(Spell *akSpell*)**

- Removes the specified spell from this actor.

**[ResetHealthAndLimbs](/wiki/ResetHealthAndLimbs_-_Actor)()**

- Resets this actor's health and limb state.

**[RestoreActorValue](/wiki/RestoreActorValue_-_Actor)(String *asValueName*, Float *afAmount*)**

- Restores damage done to the specified actor value.

**[RestoreAV](/wiki/RestoreActorValue_-_Actor)(String *asValueName*, Float *afAmount*)**

- Alias for RestoreActorValue().

**[Resurrect](/wiki/Resurrect_-_Actor)()**

- Resurrects this actor.

**[SendAssaultAlarm](/wiki/SendAssaultAlarm_-_Actor)()**

- Has this actor behave as if they were assaulted.

**[SendTrespassAlarm](/wiki/SendTrespassAlarm_-_Actor)(Actor *akCriminal*)**

- Has this actor behave as if they caught the criminal trespassing

**[SetActorValue](/wiki/SetActorValue_-_Actor)(String *asValueName*, Float *afValue*)**

- Sets the specified actor value on the actor to the passed-in value.

**[SetAlert](/wiki/SetAlert_-_Actor)(Bool *abAlerted*)**

- Flags this actor as currently [alerted](/wiki/Category:Detection#Definitions) (or clears it)

**[SetAllowFlying](/wiki/SetAllowFlying_-_Actor)(Bool *abAllowed*)**

- Flags this actor as whether they are allowed to fly or not (lands them if they are flying and not allowed to)

**[SetAllowFlyingEx](/wiki/SetAllowFlyingEx_-_Actor)(Bool *abAllowed*, Bool *abAllowCrash*, Bool *abAllowSearch*)**

- Sets whether this actor is allowed to fly or not. If not, and they are flying, will land the actor.

**[SetAlpha](/wiki/SetAlpha_-_Actor)(Float *afTargetAlpha*, Bool *abFade*)**

- Sets this actor's alpha transparency - optionally fading to that value rather then popping.

**[SetAttackActorOnSight](/wiki/SetAttackActorOnSight_-_Actor)(Bool *abAttackOnSight*)**

- Flags this actor to be attacked by all actors when detected.

**[SetAV](/wiki/SetActorValue_-_Actor)(String *asValueName*, Float *afValue*)**

- Alias for SetActorValue().

**[SetBribed](/wiki/SetBribed_-_Actor)(Bool *abBribe*)**

- Sets if this actor is being bribed by the player.

**[SetCrimeFaction](/wiki/SetCrimeFaction_-_Actor)(Faction *akFaction*)**

- Sets the faction that this actor reports crimes to.

**[SetCriticalStage](/wiki/SetCriticalStage_-_Actor)(Int *aiStage*)**

- Sets this actor's current critical stage (applying any related effects)

**[SetDoingFavor](/wiki/SetDoingFavor_-_Actor)(Bool *abDoingFavor*)**

- Flags this actor as doing a favor for the player.

**[SetDontMove](/wiki/SetDontMove_-_Actor)(Bool *abDontMove*)**

- Flags/unflags this actor as "don't move".

**[SetExpressionOverride](/wiki/SetExpressionOverride_-_Actor)(Int *aiMood*, Int *aiStrength*)**

- Sets an expression override on this actor.

**[SetEyeTexture](/wiki/SetEyeTexture_-_Actor)(TextureSet *akTexture*)**

- Forces a new eye texture on the actor.

**[SetFactionRank](/wiki/SetFactionRank_-_Actor)(Faction *akFaction*, Int *aiRank*)**

- Sets this actor's rank in the specified faction, adding it to the faction if necessary.

**[SetForcedLandingMarker](/wiki/SetForcedLandingMarker_-_Actor)(ObjectReference *aMarker*)**

- Forces the landing marker for this actor to the passed-in one.

**[SetGhost](/wiki/SetGhost_-_Actor)(Bool *abIsGhost*)**

- Sets this actor as a ghost or not.

**[SetHeadTracking](/wiki/SetHeadTracking_-_Actor)(Bool *abEnable*)**

- Enables or disables this actor's head tracking.

**[SetIntimidated](/wiki/SetIntimidated_-_Actor)(Bool *abIntimidate*)**

- Sets if this actor is being intimidated by the player.

**[SetLookAt](/wiki/SetLookAt_-_Actor)(ObjectReference *akTarget*, Bool *abPathingLookAt*)**

- Sets this actor's look at target, optionally using it for pathing as well.

**[SetNoBleedoutRecovery](/wiki/SetNoBleedoutRecovery_-_Actor)(Bool *abAllowed*)**

- Sets or clears the "no bleedout recovery" flag on this actor.

**[SetNotShowOnStealthMeter](/wiki/SetNotShowOnStealthMeter_-_Actor)(Bool *abNotShow*)**

- Sets this actor to not effect the detection level on the stealth meter if he is not hostile to the player

**[SetOutfit](/wiki/SetOutfit_-_Actor)(Outfit *akOutfit*, Bool *abSleepOutfit*)**

- Change the default or sleep outfit and queue the models to be worn now.

**[SetPlayerControls](/wiki/SetPlayerControls_-_Actor)(Bool *abControls*)**

- Set/reset whether player input being sent to the actor.

**[SetPlayerResistingArrest](/wiki/SetPlayerResistingArrest_-_Actor)()**

- Flags the player as resisting arrest from this actor's faction.

**[[setplayerteammate-actor|SetPlayerTeammate]](Bool *abTeammate*, Bool *abCanDoFavor*)**

- Sets (or clears) this actor as a teammate of the player and if the teammate can do favors.

**[SetRace](/wiki/SetRace_-_Actor)(Race *akRace*)**

- Sets the actor's race

**[SetRelationshipRank](/wiki/SetRelationshipRank_-_Actor)(Actor *akOther*, Int *aiRank*)**

- Sets the relationship rank between this actor and another.

**[SetRestrained](/wiki/SetRestrained_-_Actor)(Bool *abRestrained*)**

- Flags this actor as restrained or not.

**[SetSubGraphFloatVariable](/wiki/SetSubGraphFloatVariable_-_Actor)(String *asVariableName*, Float *afValue*)**

- Set a variable on all of an actor's sub graphs.

**[SetUnconscious](/wiki/SetUnconscious_-_Actor)(Bool *abIsUnconscious*)**

- Sets this actor as unconscious or not.

**[SetVehicle](/wiki/SetVehicle_-_Actor)(ObjectReference *akVehicle*)**

- Attaches or detaches this actor from a vehicle.

**[SetVoiceRecoveryTime](/wiki/SetVoiceRecoveryTime_-_Actor)(Float *afTime*)**

- Sets the voice recovery time on the actor.

**[ShowBarterMenu](/wiki/ShowBarterMenu_-_Actor)()**

- Shows the barter menu for this actor.

**[ShowGiftMenu](/wiki/ShowGiftMenu_-_Actor)()**

- Shows the give/take menu for this actor.

**[StartCannibal](/wiki/StartCannibal_-_Actor)(Actor *akTarget*)**

- Has the actor feed on a dead actor.

**[StartCombat](/wiki/StartCombat_-_Actor)(Actor *akTarget*)**

- Attempts to initiate combat with the other actor.

**[StartDeferredKill](/wiki/StartDeferredKill_-_Actor)()**

- Puts the actor into a Deferred Kill state

**[StartSneaking](/wiki/StartSneaking_-_Actor)()**

- Forces this actor to start sneaking.

**[StartVampireFeed](/wiki/StartVampireFeed_-_Actor)(Actor *akTarget*)**

- Has the actor vampire feed on a sleeping actor

**[StopCombat](/wiki/StopCombat_-_Actor)()**

- Removes this actor from combat.

**[StopCombatAlarm](/wiki/StopCombatAlarm_-_Actor)()**

- Stops all combat and alarms against this actor.

**Bool [TrapSoul](/wiki/TrapSoul_-_Actor)(Actor *akTarget*)**

- Attempts to soul trap the target actor - and returns if it succeeded or not.

**[UnequipAll](/wiki/UnequipAll_-_Actor)()**

- Unequips all items from this actor.

**[UnequipItem](/wiki/UnequipItem_-_Actor)(Form *akItem*, Bool *abPreventEquip*, Bool *abSilent*)**

- Unequips an item from this actor.

**[UnequipItemSlot](/wiki/UnequipItemSlot_-_Actor)(Int *aiSlot*)**

- Forces this actor to unequip all armor on the given slot.

**[UnequipShout](/wiki/UnequipShout_-_Actor)(Shout *akShout*)**

- Unequips the specified shout from this actor.

**[UnequipSpell](/wiki/UnequipSpell_-_Actor)(Spell *akSpell*, Int *aiSource*)**

- Unequips the specified spell from the specified source on this actor.

**[UnlockOwnedDoorsInCell](/wiki/UnlockOwnedDoorsInCell_-_Actor)()**

- Has this actor unlock any doors he owns in the cell he's currently in (if it is an interior).

**Bool [WillIntimidateSucceed](/wiki/WillIntimidateSucceed_-_Actor)()**

- Returns whether an intimidation attempt by the player against this actor will succeed or not.

**Bool [WornHasKeyword](/wiki/WornHasKeyword_-_Actor)(Keyword *akKeyword*)**

- Returns whether or not this actor is wearing anything with the specified keyword.

## Special Edition Exclusive Functions

**Bool [IsOverEncumbered](/wiki/IsOverEncumbered_-_Actor)()**

- Is the actor currently over-encumbered?

**Float [GetActorValueMax](/wiki/GetActorValueMax_-_Actor)(String *asValueName*)**

- Retrieves the specified actor value's maximum value - taking into account buffs and debuffs.

**Float [GetAVMax](/wiki/GetActorValueMax_-_Actor)(String *asValueName*)**

- Alias for GetActorValueMax().

**Armor [GetEquippedArmorInSlot](/wiki/GetEquippedArmorInSlot_-_Actor)(Int *aiSlot*)**

- Obtain the armor currently equipped in the specified slot.

**Float [[getwarmthrating-actor|GetWarmthRating]]()**

- Obtains the total "warmth rating" for the actor

**[SendLycanthropyStateChanged](/wiki/SendLycanthropyStateChanged_-_Actor)(Bool *abIsWerewolf*)**

- Tells anyone who cares that the lycanthropy state of this actor has changed

**[SendVampirismStateChanged](/wiki/SendVampirismStateChanged_-_Actor)(bool *abIsVampire*)**

- Tells anyone who cares that the vampirism state of this actor has changed

## SKSE Member Functions

**Form [GetWornForm](/wiki/GetWornForm_-_Actor)(Int *slotMask*)**

- Returns the form of the item worn with the specified slotMask.

**Int [GetWornFormId](/wiki/GetWornFormId_-_Actor)(Int *slotMask*)**

- Returns the formID of the item worn with the specified slotMask.

**Form [GetEquippedObject](/wiki/GetEquippedObject_-_Actor)(Int *location*)**

- Returns the object currently equipped in the specified location.

**Int [GetEquippedItemId](/wiki/GetEquippedItemId_-_Actor)(Int *location*)**

- Returns the FormID of the currently equipped object in the specified location.

**Int [GetSpellCount](/wiki/GetSpellCount_-_Actor)()**

- Returns the number of added spells for the actor.

**Spell [GetNthSpell](/wiki/GetNthSpell_-_Actor)(Int *n*)**

- Returns the specified added spell for the actor.

**[QueueNiNodeUpdate](/wiki/QueueNiNodeUpdate_-_Actor)()**

- Updates modifications linked to the actor.

**[RegenerateHead](/wiki/RegenerateHead_-_Actor)()**

- Updates the actor's head mesh.

**[EquipItemEx](/wiki/EquipItemEx_-_Actor)(Form *item*, Int *equipSlot*, Bool *preventUnequip*, Bool *equipSound*)**

- Forces this actor to equip the first item in the specified form's extralist to the specified slot.

**[EquipItemById](/wiki/EquipItemById_-_Actor)(Form *item*, Int *itemId*, Int *equipSlot*, Bool *preventUnequip*, Bool *equipSound*)**

- Forces this actor to equip the specified item to the specified slot.

**[UnequipItemEx](/wiki/UnequipItemEx_-_Actor)(Form *item*, Int *equipSlot*, Bool *preventEquip*)**

- Force unequips the specified item at the specified slot.

**[ChangeHeadPart](/wiki/ChangeHeadPart_-_Actor)(HeadPart *hPart*)**

- Adds a headpart, if the type exists it will replace.

**[ReplaceHeadPart](/w/index.php?title=ReplaceHeadPart_-_Actor&action=edit&redlink=1)(HeadPart *oPart*, HeadPart *newPart*)**

- Replaces a headpart on the loaded mesh. This does not affect the ActorBase, both old an new headparts must exist and be of the same type.

**[UpdateWeight](/wiki/UpdateWeight_-_Actor)(Float *neckDelta*)**

- Visually updates the actor's weight.

**Bool [IsAIEnabled](/wiki/IsAIEnabled_-_Actor)()**

- Returns whether the actor's AI is enabled

**Bool [IsSwimming](/wiki/IsSwimming_-_Actor)()**

- Returns whether the actor is currently swimming.

**[SheatheWeapon](/wiki/SheatheWeapon_-_Actor)()**

- Sheathes the actor's weapon.

**Faction[] [GetFactions](/wiki/GetFactions_-_Actor)(int *minRank*, int *maxRank*)**

- Returns all factions with the specified min and max ranks (-128 to 127)

## Events

**[OnCombatStateChanged](/wiki/OnCombatStateChanged_-_Actor)(Actor *akTarget*, Int *aeCombatState*)**

- Sent when this actor's combat state changes.

**[OnDeath](/wiki/OnDeath_-_Actor)(Actor *akKiller*)**

- Event received when this actor dies.

**[OnDying](/wiki/OnDying_-_Actor)(Actor *akKiller*)**

- Event received when this actor begins to die.

**[OnEnterBleedout](/wiki/OnEnterBleedout_-_Actor)()**

- Event received when this object enters bleedout.

**[OnGetUp](/wiki/OnGetUp_-_Actor)(ObjectReference *akFurniture*)**

- Event received when this actor gets up off the specified furniture.

**[OnLocationChange](/wiki/OnLocationChange_-_Actor)(Location *akOldLoc*, Location *akNewLoc*)**

- Event received when the actor moves from one location to another.

**[OnObjectEquipped](/wiki/OnObjectEquipped_-_Actor)(Form *akBaseObject*, ObjectReference *akReference*)**

- Event received when this actor equips an object.

**[OnObjectUnequipped](/wiki/OnObjectUnequipped_-_Actor)(Form *akBaseObject*, ObjectReference *akReference*)**

- Event received when this actor unequips an object.

**[OnPackageChange](/wiki/OnPackageChange_-_Actor)(Package *akOldPackage*)**

- Event received when this actor changes away from a package.

**[OnPackageEnd](/wiki/OnPackageEnd_-_Actor)(Package *akOldPackage*)**

- Event received when this actor ends a package.

**[OnPackageStart](/wiki/OnPackageStart_-_Actor)(Package *akNewPackage*)**

- Event received when this actor starts running a new package.

**[OnPlayerBowShot](/wiki/OnPlayerBowShot_-_Actor)(Weapon *akWeapon*, Ammo *akAmmo*, Float *afPower*, Bool *abSunGazing*)**

- Event called when the actor is the player, and the player has fired a bow.

**[OnPlayerLoadGame](/wiki/OnPlayerLoadGame_-_Actor)()**

- Event received by the player actor when a saved game is loaded.

**[OnRaceSwitchComplete](/wiki/OnRaceSwitchComplete_-_Actor)()**

- Event received when this actor finishes switching races.

**[OnSit](/wiki/OnSit_-_Actor)(ObjectReference *akFurniture*)**

- Event received when this actor sits on the specified furniture.

## Special Edition Exclusive Events

**[OnLycanthropyStateChanged](/wiki/OnLycanthropyStateChanged_-_Actor)(Bool *abIsWerewolf*)**

- Event received when the lycanthropy state of this actor changes

**[OnPlayerFastTravelEnd](/wiki/OnPlayerFastTravelEnd_-_Actor)(Float *afTravelGameTimeHours*)**

- Event received when the player finishes fast travel.

**[OnVampirismStateChanged](/wiki/OnVampirismStateChanged_-_Actor)(bool *abIsVampire*)**

- Event received when the vampirism state of this actor changes

**[OnVampireFeed](/wiki/OnVampireFeed_-_Actor)(Actor *akTarget*)**

- Event received when this actor feeds on another, as a vampire

## Notes

- You may not attach a script to an actor if that actor would be used by a leveled actor list. If an actor is used in a leveled actor list, its "Scripts" section will be disabled.
  - There is a workaround for this in cases where you need actors to be both leveled and scripted - you can create a constant/self magic effect and apply that at the race level. For example, the FXDragonBloodDamageScript handles applying some special blood FX to dragons through combat. Since dragons are used to populate leveled lists, however, this script is attached to AbFXDragonBloodDamage, which is an effect on the AbDragonBloodFX spell. That's then assigned as a special racial ability of the DragonRace. You can see a similar example in how the WispMothers work, too.

