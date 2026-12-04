ScriptName TES4_GreetOpenWatch extends Quest Hidden
{Broadcasts TES4GreetOpen on the dialogue gate's rising edge (the moment a
conversation opens), and delivers TES4GreetFired for the whole beat: from the
first scene until TES4_SCENE_TAIL after the beat's closing edge (re-armed while
within TES4_SCENE_MAX of the first scene), so a sibling whose engine pick runs
late still retires -- a freshly registered greet also pulls the scene with
TES4GreetSceneAsk and is answered on the spot. Delivery is generous; the cell
scope on the receivers is what rejects foreign beats. Re-broadcasts are sent ON
the original opener and carry asArg "watch" so their own receipt never extends
the span. The listeners are re-registered every update because SKSE
registrations do not survive a save load (Form.psc). Attached to the
start-enabled TES4GreetOpenWatch quest.
See docs/reference/package_ai_contracts.md#a-force-greet-must-be-able-to-retire}

GlobalVariable Property TES4DialogueOpen Auto

Float TES4_SCENE_TAIL = 120.0
Float TES4_SCENE_MAX = 600.0

Bool TES4_wasOpen
Float TES4_sceneBorn
Float TES4_sceneAt
Form TES4_sceneOpener

Event OnInit()
  RegisterForModEvent("TES4GreetFired", "OnGreetFired")
  RegisterForModEvent("TES4GreetSceneAsk", "OnSceneAsk")
  RegisterForSingleUpdate(0.5)
EndEvent

Event OnGreetFired(String asEventName, String asArg, Float afArg, Form akSender)
  If asArg != "watch" && akSender
    TES4_sceneBorn = Utility.GetCurrentRealTime()
    TES4_sceneAt = TES4_sceneBorn
    TES4_sceneOpener = akSender
  EndIf
EndEvent

Event OnSceneAsk(String asEventName, String asArg, Float afArg, Form akSender)
  If TES4_deliveryLive()
    TES4_sceneOpener.SendModEvent("TES4GreetFired", "watch")
  EndIf
EndEvent

Bool Function TES4_deliveryLive()
  If !TES4_sceneOpener
    Return False
  EndIf
  Float now = Utility.GetCurrentRealTime()
  If now - TES4_sceneBorn >= TES4_SCENE_MAX
    Return False
  EndIf
  If TES4DialogueOpen && TES4DialogueOpen.GetValue() > 0.0
    Return True
  EndIf
  Return now - TES4_sceneAt < TES4_SCENE_TAIL
EndFunction

Event OnUpdate()
  RegisterForModEvent("TES4GreetFired", "OnGreetFired")
  RegisterForModEvent("TES4GreetSceneAsk", "OnSceneAsk")
  Bool open = TES4DialogueOpen && TES4DialogueOpen.GetValue() > 0.0
  If open && !TES4_wasOpen
    SendModEvent("TES4GreetOpen")
  EndIf
  If !open && TES4_wasOpen && TES4_sceneOpener
    If Utility.GetCurrentRealTime() - TES4_sceneBorn < TES4_SCENE_MAX
      TES4_sceneAt = Utility.GetCurrentRealTime()
    EndIf
  EndIf
  TES4_wasOpen = open
  If TES4_deliveryLive()
    TES4_sceneOpener.SendModEvent("TES4GreetFired", "watch")
  EndIf
  RegisterForSingleUpdate(0.5)
EndEvent