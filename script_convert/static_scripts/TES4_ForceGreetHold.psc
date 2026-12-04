ScriptName TES4_ForceGreetHold extends Package Hidden
{OnBegin fragment of a converted force greet: holds the exit while a line offers
choices, and retires the greeting BEAT's queue when one of its conversations
opens. Scoped by place, not time: the scene event is sent ON the opener, and a
receiver latches only in the opener's cell -- that single signal separates every
measured site (the FGC06 queue is one cell; the MQ06 Jauffre casualty is in
another; both beats sit on topic 000000C8, so topic cannot separate them, and a
registration window rejected a same-beat member whose engine pick ran late).
Evidence: docs/commentary/tes5_import_package.md#force-greet-scene-retire.
No waits: a latent call in a package fragment is dropped with the picking stack.
Latch unbound = the source flagged the greet Once Per Day (its own engine flag
retires it).
See docs/reference/package_ai_contracts.md#a-force-greet-must-be-able-to-retire}

GlobalVariable Property Latch Auto

Actor TES4_greetActor

Function Fragment_0(Actor akActor)
  TES4Polyfill.HoldExitUntilAnswered(akActor)
  TES4_greetActor = akActor
  RegisterForModEvent("TES4GreetOpen", "OnGreetOpened")
  RegisterForModEvent("TES4GreetFired", "OnGreetFired")
  SendModEvent("TES4GreetSceneAsk")
  TES4_speakRetire()
EndFunction

Event OnGreetOpened(String asEventName, String asArg, Float afArg, Form akSender)
  TES4_speakRetire()
EndEvent

Event OnGreetFired(String asEventName, String asArg, Float afArg, Form akSender)
  ObjectReference opener = akSender as ObjectReference
  If !opener || !TES4_greetActor
    Return
  EndIf
  Cell beatCell = opener.GetParentCell()
  If !beatCell || beatCell != TES4_greetActor.GetParentCell()
    Return
  EndIf
  TES4_retire()
EndEvent

Function TES4_speakRetire()
  If TES4_greetActor && TES4_greetActor.IsInDialogueWithPlayer()
    TES4_retire()
    TES4_greetActor.SendModEvent("TES4GreetFired")
  EndIf
EndFunction

Function TES4_retire()
  If Latch
    Latch.SetValue(1000000.0)
  EndIf
  If TES4_greetActor
    TES4_greetActor.EvaluatePackage()
  EndIf
EndFunction