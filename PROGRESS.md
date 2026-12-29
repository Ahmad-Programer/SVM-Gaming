# SVM-Gaming — Development Progress

Update this file after every small task. A checked item means the task has been completed; runtime verification is recorded separately.

## Phase 0 — Repository foundation
- [x] Create the project root and initial folder structure.
- [x] Add `AGENTS.md` with the development and safety rules.
- [x] Add `PROJECT_SPEC.md` with requirements and architecture.
- [x] Add `.gitignore` for Python, IDE, runtime, model, and build files.
- [x] Add `requirements.txt` for the agreed technology stack.
- [ ] Initialize Git repository and make the first commit (user action).

## Phase 1 — Application skeleton and HCI foundation
- [x] Add a minimal PySide6 `main.py` entry point.
- [x] Define the shared `InputEvent` model in `core/events.py`.
- [x] Add pytest unit tests for event fields, validation, and immutability.
- [x] Document the initial gesture vocabulary and proposed mappings.
- [x] Document hand-only, voice-only, and combined modes.
- [x] Document the screen inventory and text wireframes.
- [x] Prepare eight user interview questions.
- [ ] Run the GUI on the target Windows/Python 3.12 environment.
- [ ] Confirm the window opens and closes correctly on Windows.
- [ ] Review wireframes and interview questions with representative users.
- [ ] Commit Phase 1 after local verification (user action).

## Phase 2 — PySide6 UI foundation
- [ ] Build the dark theme and reusable UI components.
- [ ] Implement navigation and the Home screen.
- [ ] Implement Mode Selection and Device Setup screens.
- [ ] Implement accessible status, focus, and error components.
- [ ] Test keyboard navigation, contrast, and text scaling.

## Phase 3 — Webcam and hand gesture recognition
- [ ] Implement camera permission/device selection and lifecycle.
- [ ] Add OpenCV frame capture with explicit cleanup.
- [ ] Integrate MediaPipe Tasks Gesture Recognizer and a compatible `.task` model.
- [ ] Add confidence filtering and unknown-gesture handling.
- [ ] Add hand-loss detection and safe release notification.
- [ ] Test camera unavailable, permission denied, and hand-loss cases.

## Phase 4 — Voice recognition
- [ ] Implement sounddevice microphone lifecycle and permission/status UI.
- [ ] Integrate Vosk English recognition.
- [ ] Evaluate faster-whisper or Vosk Hindi for Urdu tests.
- [ ] Add command normalization, confidence filtering, and unknown-command handling.
- [ ] Ensure audio buffers are not persisted by default.
- [ ] Test microphone unavailable and recognition failure cases.

## Phase 5 — Keyboard/mouse control and safety
- [ ] Implement validated mapping definitions.
- [ ] Implement a centralized held-key/button tracker.
- [ ] Implement down, up, and tap actions.
- [ ] Implement pause/stop and global F12 handling.
- [ ] Release all held inputs on pause, stop, hand loss, errors, and exit.
- [ ] Test release behavior and repeated/duplicate events.

## Phase 6 — Combined mode
- [ ] Implement source filtering for all three modes.
- [ ] Define deterministic conflict resolution.
- [ ] Prioritize pause/stop and release events.
- [ ] Test simultaneous and contradictory hand/voice events.

## Phase 7 — Game profiles and mapping UI
- [ ] Add supported-game profiles.
- [ ] Build gesture/voice mapping editor.
- [ ] Add validation and restore-default behavior.
- [ ] Test profiles with selected games.

## Phase 8 — SQLite, configuration, and testing
- [ ] Add JSON settings loading/saving.
- [ ] Add SQLite schema and repositories.
- [ ] Add unit tests for events, mappings, modes, and safety.
- [ ] Add integration tests with mocked devices.
- [ ] Run the full pytest suite and record results.

## Phase 9 — Packaging and release
- [ ] Configure PyInstaller.
- [ ] Include required model/resource files correctly.
- [ ] Build a Windows executable.
- [ ] Test on a clean Windows environment.
- [ ] Document installation, permissions, known limitations, and troubleshooting.

## Current verification notes
- Static syntax compilation and event-model checks: passed in the build environment.
- Event pytest suite: passed in the build environment.
- PySide6 GUI launch: not run here; verify on Windows with Python 3.12 and installed dependencies.
- No recognition or game-control behavior is implemented in Phases 0–1.

- [x] Create main application window with dark theme and sidebar navigation.
- [x] Add six navigation pages: Home, Mode Selection, Device Setup, Game Selection, Settings, and Help.