ScriptName TES4_ForceGreetDone extends Package Hidden
{Shared fragments of the TES4ForceGreets pool packages: OnEnd empties the alias
(Slot) that handed the actor this package (the retire pattern of vanilla's
PF_WITavernServerGreetPlayer), and OnBegin holds the conversation's exit until a
line's choices are answered (TES4Polyfill.HoldExitUntilAnswered) while joining
the greeting-beat scene under the same place scope as TES4_ForceGreetHold: a
scene sent on its opener clears this slot only in the opener's cell, and never
mid-conversation.
See docs/reference/package_ai_contracts.md#a-force-greet-must-be-able-to-retire}

Int Property Slot Auto

Actor TES4_greetActor

Function Fragment_0(Actor akActor)
  TES4_clearSlot(akActor)
EndFunction

Function Fragment_Hold(Actor akActor)
  TES4Polyfill.HoldExitUntilAnswered(akActor)
  TES4_greetActor = akActor
  RegisterForModEvent("TES4GreetOpen", "OnGreetOpened")
  RegisterForModEvent("TES4GreetFired", "OnGreetFired")
  SendModEvent("TES4GreetSceneAsk")
EndFunction

Event OnGreetOpened(String asEventName, String asArg, Float afArg, Form akSender)
  If TES4_greetActor && TES4_greetActor.IsInDialogueWithPlayer()
    TES4_greetActor.SendModEvent("TES4GreetFired")
  EndIf
EndEvent

Event OnGreetFired(String asEventName, String asArg, Float afArg, Form akSender)
  ObjectReference opener = akSender as ObjectReference
  If !opener || !TES4_greetActor
    Return
  EndIf
  If TES4_greetActor.IsInDialogueWithPlayer()
    Return
  EndIf
  Cell beatCell = opener.GetParentCell()
  If !beatCell || beatCell != TES4_greetActor.GetParentCell()
    Return
  EndIf
  TES4_clearSlot(TES4_greetActor)
  TES4_greetActor.EvaluatePackage()
EndEvent

Function TES4_clearSlot(Actor akActor)
  ReferenceAlias owner = GetOwningQuest().GetAlias(Slot) as ReferenceAlias
  If owner && owner.GetReference() == akActor
    owner.Clear()
  EndIf
EndFunction