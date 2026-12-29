# SVM-Gaming — HCI Wireframes and User Interview Guide

These are text-only planning wireframes. They describe the intended layout and behavior; they are not implemented screens.

## 1. Welcome / Home

```text
+--------------------------------------------------------------------------------+
| SVM-Gaming                                      Help (?)   Settings (gear)      |
+--------------------------------------------------------------------------------+
|                                                                                |
|                         SVM-GAMING                                             |
|             Play selected PC games with gestures and voice                     |
|                                                                                |
|                 [ Get Started / Set Up Controls ]                              |
|                                                                                |
|       Camera: Not connected        Microphone: Not connected                   |
|                                                                                |
|       Privacy: Camera and microphone data are not recorded by default.         |
|                                                                                |
|       [ How it works ]                          [ Accessibility options ]       |
+--------------------------------------------------------------------------------+
| Status: Not running                                      Version / About       |
+--------------------------------------------------------------------------------+
```

Primary task: understand the product and begin setup. Device status and privacy are visible without entering settings.

## 2. Mode Selection

```text
+--------------------------------------------------------------------------------+
| < Back                         Choose a control mode                Step 1 of 4 |
+--------------------------------------------------------------------------------+
|  [ Hand-only ]                  [ Voice-only ]                 [ Combined ]     |
|  Webcam gestures                Spoken commands                Both inputs     |
|  Camera required                Microphone required             Both required   |
|                                                                                |
|  Selected mode: Hand-only                                                      |
|  You can change this later in Settings.                                        |
|                                                                                |
|                                      [ Continue ]                              |
+--------------------------------------------------------------------------------+
```

Primary task: select a mode. Each option explains which device is needed. Selection must be keyboard accessible.

## 3. Device Setup

```text
+--------------------------------------------------------------------------------+
| < Back                            Device setup                       Step 2 of 4 |
+--------------------------------------------------------------------------------+
| CAMERA                                                                         |
| Status: Not connected     Camera: [ Select camera v ]                          |
| [ Enable camera ]   [ Test camera ]                                             |
| Preview: [ Camera preview appears here after permission is granted ]            |
|                                                                                |
| MICROPHONE                                                                     |
| Status: Not connected     Microphone: [ Select microphone v ]                  |
| [ Enable microphone ] [ Test microphone ]                                      |
| Input level: [--------------------]                                            |
|                                                                                |
| Privacy: Live data is processed for control; raw recordings are not saved      |
| by default. You can disable either device at any time.                         |
|                                                 [ Continue ]                   |
+--------------------------------------------------------------------------------+
```

Primary task: explicitly enable and test only the devices required by the selected mode. Permission denial must show a recovery explanation.

## 4. Gesture & Voice Calibration

```text
+--------------------------------------------------------------------------------+
| < Back                         Test your controls                    Step 3 of 4 |
+--------------------------------------------------------------------------------+
| Mode: Hand-only                                                               |
|                                                                                |
| CAMERA / INPUT AREA                   RECOGNITION RESULT                       |
| +---------------------------+         Gesture: Open Palm                       |
| |                           |         Confidence: 0.94                         |
| |     Live preview          |         Status: Recognized                       |
| |                           |         [ Try again ]                            |
| +---------------------------+                                                  |
|                                                                                |
| Confidence threshold: [--------o-----] 0.75                                   |
|                                                                                |
| Gesture guide: Open Palm | Fist | Thumb Up | Victory | Pointing Up             |
| Voice command guide is shown when Voice-only or Combined is selected.          |
|                                             [ Continue ]                       |
+--------------------------------------------------------------------------------+
```

Primary task: test recognition and adjust sensitivity. Unknown/low-confidence results are shown as ignored, not converted to game actions.

## 5. Game Selection

```text
+--------------------------------------------------------------------------------+
| < Back                            Select a game                       Step 4 of 4 |
+--------------------------------------------------------------------------------+
| Search games: [____________________________]                                   |
|                                                                                |
| [ Game profile card ]     [ Game profile card ]      [ Game profile card ]     |
| Name / icon               Name / icon                Name / icon               |
| Supported                 Supported                  Not configured            |
| [ Select ]                [ Select ]                 [ Set up ]                |
|                                                                                |
| Selected game: [Game name]                                                    |
| Controls: 8 mapped | Last edited: --                                          |
|                                                     [ Configure controls ]     |
+--------------------------------------------------------------------------------+
```

Primary task: choose a supported game profile. Unsupported games must be clearly labeled rather than appearing ready.

## 6. Control Mapping

```text
+--------------------------------------------------------------------------------+
| < Back                         Configure controls                              |
+--------------------------------------------------------------------------------+
| Input type       Recognized input       Game action       Behavior              |
| Hand             Open Palm               W                 down/up               |
| Hand             Victory                 Space             tap                  |
| Voice            "jump"                  Space             tap                  |
| Voice            "move forward"          W                 down/up               |
|                                                                                |
| [ Add mapping ]   [ Edit selected ]   [ Remove ]   [ Restore defaults ]        |
|                                                                                |
| Safety: F12 pauses globally. Pause/Stop releases all held controls.             |
| Unknown and low-confidence input is ignored.                                   |
|                                                   [ Save profile ]             |
+--------------------------------------------------------------------------------+
```

Primary task: understand and edit mappings. The UI must explain down/up/tap and prevent invalid or conflicting mappings.

## 7. Gameplay / Control Dashboard

```text
+--------------------------------------------------------------------------------+
| SVM-Gaming       Game: [Selected game]       Mode: Combined     [ PAUSED ]      |
+--------------------------------------------------------------------------------+
| CAMERA                 MICROPHONE                 RECOGNITION                  |
| Connected              Connected                  Ready                        |
| Hand: Detected         Voice: Listening           Last input: "jump"           |
|                                                                                |
| +-----------------------------------+    +----------------------------------+  |
| | Gesture preview / hand status     |    | Recent events                    |  |
| |                                   |    | 02:10  Hand  Victory   Accepted   |  |
| |                                   |    | 02:11  Voice jump     Accepted   |  |
| +-----------------------------------+    +----------------------------------+  |
|                                                                                |
|                 [ Resume ]             [ Pause ]             [ STOP ]           |
|                                                                                |
| Global shortcut: F12 Pause/Resume. Stop and pause release all held keys.        |
+--------------------------------------------------------------------------------+
```

Primary task: monitor operation and quickly pause/stop. Pause and Stop must remain visible and keyboard reachable.

## 8. Settings & Accessibility

```text
+--------------------------------------------------------------------------------+
| < Back                         Settings & Accessibility                        |
+--------------------------------------------------------------------------------+
| GENERAL                 DEVICES                  ACCESSIBILITY                  |
| Language [English v]    Camera [device v]        Text size [Small--Large]       |
| Start with Windows [ ]  Microphone [device v]    High contrast [ ]             |
|                                                                                |
| INPUT                   PRIVACY                  SHORTCUTS                      |
| Confidence [0.75]       Save raw video [OFF]     Global pause: F12             |
| Gesture sensitivity     Save raw audio [OFF]     Stop: [Configurable]          |
|                                                                                |
| [ Save changes ]   [ Cancel ]                                                 |
+--------------------------------------------------------------------------------+
```

Primary task: adjust preferences. Privacy defaults remain off; risky settings require clear explanation and explicit opt-in.

## 9. Help / Troubleshooting

```text
+--------------------------------------------------------------------------------+
| < Back                              Help                                       |
+--------------------------------------------------------------------------------+
| [ Getting started ] [ Gesture guide ] [ Voice commands ] [ Troubleshooting ]   |
|                                                                                |
| Common issue: Camera not detected                                              |
| 1. Check that the camera is connected.                                         |
| 2. Check Windows camera permissions.                                           |
| 3. Close other apps that may be using the camera.                              |
| 4. Select the camera again and press Test camera.                              |
|                                                                                |
| Safety: Press F12 to pause. Use Stop to end the session.                       |
| All held controls are released on pause, stop, or a critical error.            |
+--------------------------------------------------------------------------------+
```

Primary task: help users solve problems without technical knowledge. Use short steps and explain errors in plain language.

---

## Eight user interview questions

Ask these questions before finalizing gesture choices and screen flows. Avoid leading participants toward a preferred answer.

1. **Gaming habits:** Which PC games do you play most often, and what keyboard or mouse controls do you use in those games?
2. **Current difficulties:** Are there any game controls or repeated movements that are difficult, tiring, or uncomfortable for you? Please describe only what you are comfortable sharing.
3. **Preferred input:** Would you rather control a game with hand gestures, voice commands, or a combination? Why?
4. **Gesture comfort:** Which simple hand movements feel comfortable and easy to repeat? Are there movements you would prefer the app not to require?
5. **Voice environment:** In what situations would voice commands work well or poorly for you (for example, background noise, privacy, or sharing a room)?
6. **Safety and confidence:** What should the app do when it misunderstands a gesture or command? How would you prefer to pause or stop immediately?
7. **Interface clarity:** What information would you need to see while playing to feel confident that the camera, microphone, and controls are working?
8. **Setup and privacy:** What would make setup easy for you, and what camera/microphone privacy information or controls would you expect before starting?

### Interview notes template

- Participant code (do not record a real name unless necessary and consented):
- Date:
- Game/control context:
- Key needs:
- Comfortable gestures:
- Voice preferences:
- Safety concerns:
- Accessibility needs:
- Suggested UI changes:
- Follow-up actions:
