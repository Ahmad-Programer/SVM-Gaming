# SVM-Gaming — Project Specification

**Document status:** Initial specification (Phases 0–1)  
**Target platform:** Windows 10/11  
**Python version:** 3.12

## 1. Project overview

SVM-Gaming is a Windows desktop accessibility application that allows users to control selected PC games using webcam hand gestures, voice commands, or both together. The application translates recognized inputs into safe keyboard/mouse actions.

The project is intended for university development and as an accessibility aid. It must be configurable, understandable, and safe to pause or stop.

## 2. Goals

1. Offer hand-only, voice-only, and combined control modes.
2. Recognize a limited, configurable set of gestures and voice commands.
3. Map recognized inputs to game actions such as key down, key up, and tap.
4. Show clear feedback about camera, microphone, recognition, and control state.
5. Allow users to pause globally with F12 and immediately release held keys.
6. Protect privacy by not saving raw camera or microphone recordings by default.
7. Provide a usable dark interface with accessibility-conscious interaction.

## 3. Out of scope

- Eye tracking.
- General-purpose automation of arbitrary applications.
- Recording or storing raw webcam video/audio by default.
- Supporting every PC game. Initial support is for selected games with configurable mappings.
- Online accounts, cloud synchronization, or multiplayer services unless separately approved in a future specification.

## 4. Technology requirements

| Area | Technology | Responsibility |
|---|---|---|
| Language | Python 3.12 | Application logic |
| Desktop UI | PySide6 | Windows desktop interface |
| Camera | OpenCV | Camera capture and frame preparation |
| Hand recognition | MediaPipe Tasks Gesture Recognizer | Gesture classification; use Tasks API only |
| English voice | Vosk | Offline speech recognition |
| Urdu tests | faster-whisper or Vosk Hindi | Evaluate Urdu command recognition |
| Microphone | sounddevice | Audio capture |
| Input monitoring | pynput | Global hotkey/input monitoring where appropriate |
| Game input | pydirectinput | Send mapped keyboard/mouse actions |
| Settings | JSON | User preferences and mappings |
| Local data | SQLite | Profiles, game mappings, and minimal app records |
| Tests | pytest | Unit and integration tests |
| Packaging | PyInstaller | Windows executable packaging |

The MediaPipe implementation must use the Tasks API and a compatible Gesture Recognizer `.task` model. The legacy `mediapipe.solutions` API is prohibited.

## 5. Functional requirements

### FR-01 — Modes
The user can select:
- **Hand-only:** accept hand gesture events; voice recognition is not required.
- **Voice-only:** accept voice command events; hand recognition is not required.
- **Combined:** accept both event sources according to the active mapping and conflict policy.

### FR-02 — Game selection
The user can select a supported game profile and view its configured control mappings.

### FR-03 — Gesture recognition
The system can recognize the configured gesture vocabulary from the webcam using MediaPipe Tasks Gesture Recognizer. Unknown gestures and low-confidence results are ignored.

### FR-04 — Voice recognition
The system can recognize configured English commands with Vosk. Urdu test support will be evaluated with faster-whisper or a suitable Vosk Hindi model. Unknown or low-confidence commands are ignored.

### FR-05 — Input mapping
Recognized input is converted into a shared event model and mapped to a game action. Actions support:
- `down`: press/hold a mapped key or button.
- `up`: release a mapped key or button.
- `tap`: press and release once.

### FR-06 — Safety and pause
F12 globally pauses/resumes gameplay control. On pause, stop, loss of a tracked hand, recognition/control error, or application exit, all held keys/buttons must be released. Pause state takes priority over new gameplay events.

### FR-07 — Feedback
The UI clearly displays active mode, selected game, device status, recognition state, confidence/ignored-input feedback where useful, and paused/running state.

### FR-08 — Privacy
Raw audio and video are not persisted by default. Device activation is visible and requires clear user action/permission. Only minimal settings and necessary records are stored.

### FR-09 — Configuration
The user can adjust gesture/voice mappings and confidence thresholds. Invalid or unknown mappings must not trigger game input.

### FR-10 — Error handling
Device unavailable, model missing, permission denied, and runtime errors are presented in plain language. Any failure that could leave controls held must trigger key release.

## 6. Non-functional requirements

- **Safety:** fail-safe behavior; release all held controls on every stop/failure path.
- **Privacy:** local-first processing where supported; no default raw recording.
- **Usability:** consistent navigation, clear labels, visible status, undo/recovery where applicable.
- **Accessibility:** keyboard navigation, scalable text, high contrast, non-color-only status indicators, and adjustable interaction settings.
- **Performance:** recognition should feel responsive on the target PC; measure latency during testing rather than assuming a target has been met.
- **Reliability:** input source failures must not leave game controls stuck.
- **Maintainability:** separate UI, recognition, event, control, configuration, and persistence modules.
- **Testability:** core event and safety logic should be testable without a webcam, microphone, or game running.

## 7. Initial architecture

```text
SVM-Gaming/
├── main.py                  # Application entry point
├── core/
│   └── events.py            # Shared input event contract
├── ui/                      # PySide6 windows, pages, widgets, theme
├── vision/                  # OpenCV camera + MediaPipe Tasks recognizer
├── voice/                   # sounddevice + Vosk/Whisper adapters
├── control/                 # Mapping, safety manager, game input adapter
├── config/                  # JSON settings and mapping definitions
├── database/                # SQLite connection and repositories
├── tests/                   # pytest tests
├── assets/                  # Icons and other static assets
├── models/                  # Downloaded model files (not committed by default)
├── docs/                    # HCI and project documents
└── data/                    # Runtime data (ignored by Git)
```

### Event flow

```text
Webcam -> OpenCV -> MediaPipe Tasks ----\
                                         \
                                          -> Shared InputEvent
                                         /         |
Microphone -> sounddevice -> Vosk/Whisper        v
                                          Validation + confidence gate
                                                    |
                                             Mode + mapping layer
                                                    |
                                             Safety controller
                                                    |
                                         Keyboard/mouse game adapter
```

Recognition modules report observations; they do not inject game input directly. The control layer validates mode, confidence, mapping, and pause state before acting.

## 8. Shared event contract

`core/events.py` defines one immutable event type, `InputEvent`, shared by hand, voice, and system input adapters.

Required fields:
- `source`: where the event came from, initially values such as `hand`, `voice`, or `system`.
- `name`: recognized gesture/command or event name.
- `confidence`: confidence score in the inclusive range 0.0–1.0.
- `action_type`: one of `down`, `up`, or `tap`.
- `timestamp`: Unix time in seconds, generated when the event is created if not supplied.

The event model validates its data and does not perform device I/O.

## 9. Gesture vocabulary and initial mapping proposal

The following is a **proposal for usability testing**, not a claim that these gestures are universally comfortable or already recognized by a model. Final mappings must be confirmed with users and tested for false positives, fatigue, and accessibility.

| Gesture label | Proposed meaning | Example game action |
|---|---|---|
| Open Palm | Neutral / release movement | Release movement key |
| Closed Fist | Stop / defensive action | Configurable tap or hold |
| Thumb Up | Confirm / interact | `E` tap |
| Victory (V sign) | Secondary action | `Space` tap |
| Pointing Up | Primary movement/action | Configurable action |
| Unknown | No recognized gesture | Ignore |

Safety rule: a gesture must never be the only way to recover from a stuck key. F12 and the visible Stop control remain available.

## 10. Voice command vocabulary and initial mapping proposal

Proposed English commands:
- "Start" — begin control session after confirmation if required.
- "Pause" — pause and release held controls.
- "Resume" — resume only when safe and explicitly requested.
- "Stop" — stop the session and release all held controls.
- "Move forward", "move backward", "left", "right" — mapped movement actions.
- "Jump", "interact", "fire" — configurable game actions.

Urdu support is a test objective, not a guaranteed capability. The team must evaluate language model availability, accuracy, latency, and command ambiguity before declaring support.

## 11. Modes and input conflict policy

| Mode | Accepted source | Expected behavior |
|---|---|---|
| Hand-only | Hand | Ignore voice events |
| Voice-only | Voice | Ignore hand events |
| Combined | Hand + voice | Accept both; resolve simultaneous conflicting actions safely |

Combined-mode conflict policy for the first implementation:
1. Global pause/stop always wins.
2. Release (`up`) events must not be blocked by a competing press.
3. Conflicting movement commands must not be held simultaneously unless a game profile explicitly allows it.
4. If conflict cannot be resolved safely, ignore the new event and show feedback.
5. Define and test a deterministic priority policy before implementing combined mode.

## 12. Screen inventory

1. **Welcome / Home:** project identity, short explanation, primary Start Setup action, privacy/device status.
2. **Mode Selection:** choose Hand-only, Voice-only, or Combined; explain required devices.
3. **Device Setup:** camera and microphone selection, permission/status indicators, preview/test controls, privacy note.
4. **Gesture & Voice Calibration:** test gesture/command recognition, confidence threshold, recognized label and feedback.
5. **Game Selection:** choose a supported game profile and see its status.
6. **Control Mapping:** map gestures/commands to game keys; show down/up/tap behavior and restore defaults.
7. **Gameplay / Control Dashboard:** active mode/game, device and recognition status, live event feedback, Pause, Resume, and Stop.
8. **Settings & Accessibility:** language, sensitivity/confidence, camera/microphone preferences, text size, contrast, and accessibility options.
9. **Help / Troubleshooting:** setup guidance, command list, safety explanation, and error recovery.

The initial Phase 1 `main.py` is intentionally an empty application window; these screens are documented for later phases, not implemented now.

## 13. Visual design system

A modern dark theme is proposed. Colors are centralized later in the UI theme module; these are initial design tokens.

| Token | Hex | Use |
|---|---|---|
| Background | `#10131A` | Main window background |
| Surface | `#191F2B` | Cards and panels |
| Elevated surface | `#222B3A` | Dialogs, selected panels |
| Primary | `#6C8CFF` | Primary actions and focus |
| Secondary | `#36CFC9` | Secondary highlights |
| Text | `#F4F6FB` | Main text |
| Muted text | `#A7B0C0` | Helper text |
| Border | `#303A4B` | Dividers and outlines |
| Success | `#35B779` | Ready/connected status (with text/icon) |
| Warning | `#F2B84B` | Attention status |
| Danger | `#F06464` | Stop/error status |

Design rules:
- Do not communicate status using color alone; pair it with text and/or an icon.
- Keep primary actions visually distinct and consistently placed.
- Use readable font sizes and allow scaling.
- Provide visible keyboard focus and logical tab order.
- Use plain language, consistent labels, and confirmation for risky actions.
- Keep Pause and Stop easy to find.
- Show camera/microphone activity explicitly.

## 14. Nielsen heuristic checklist

- **Visibility of system status:** show device, recognition, running, and pause state.
- **Match with the real world:** use familiar words such as Start, Pause, Stop, and game controls.
- **User control and freedom:** provide Cancel, Back, Stop, and safe recovery.
- **Consistency and standards:** keep navigation, colors, labels, and controls consistent.
- **Error prevention:** validate mappings and confidence before sending input.
- **Recognition rather than recall:** show command and gesture references in the UI.
- **Flexibility and efficiency:** provide configurable mappings and keyboard shortcuts.
- **Aesthetic/minimalist design:** show only information needed for the current task.
- **Help users recover from errors:** explain what failed and how to fix it.
- **Help and documentation:** provide a searchable/organized command guide and troubleshooting screen.

## 15. Acceptance criteria for Phases 0–1

- Repository folders exist and are clearly separated by responsibility.
- `AGENTS.md`, `PROJECT_SPEC.md`, `PROGRESS.md`, and `.gitignore` exist.
- `main.py` creates and displays a basic PySide6 window.
- `core/events.py` defines one validated shared event dataclass with the five required fields.
- Screen wireframes and eight interview questions are documented.
- No camera, microphone, recognition, key injection, database, or final screen behavior is implemented in these phases.
