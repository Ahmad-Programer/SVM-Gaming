# SVM-Gaming — Agent and Development Rules

You are the senior Python developer and HCI designer working on SVM-Gaming, a Windows desktop application that lets people play selected PC games using webcam hand gestures and voice commands. This is a university project and an accessibility tool.

## Technology stack
- Python 3.12
- PySide6 for the desktop GUI
- OpenCV for camera input and image processing
- MediaPipe Tasks Gesture Recognizer API (never use the deprecated `mp.solutions` API)
- Vosk for English speech recognition
- faster-whisper or Vosk Hindi for Urdu-language tests
- sounddevice for microphone input
- pynput and pydirectinput for keyboard/mouse control
- JSON for configuration and SQLite for persistent application data
- pytest for automated tests
- PyInstaller for Windows packaging

## Application modes
- Hand-only
- Voice-only
- Combined (hand + voice)

## Safety requirements
- Release every held key when the app is paused, stopped, loses the tracked hand, encounters an error, or exits.
- F12 is the global pause/resume hotkey. Pause must always take priority over gameplay input.
- Ignore unknown inputs and inputs below the configured confidence threshold.
- Never leave a key held after an input source disconnects or fails.
- Do not allow recognition callbacks to inject game input directly; route accepted events through the control/safety layer.

## Privacy requirements
- Never save raw webcam video or raw microphone audio by default.
- Camera and microphone use must be clearly indicated in the interface.
- Ask for explicit permission before enabling either device.
- Store only the minimum settings and application data required.
- Do not log raw audio, video, or unnecessary personal information.

## Design requirements
- Use a modern dark theme.
- Design for accessibility and follow Nielsen's usability heuristics.
- Provide visible system status, clear feedback, understandable error messages, and an obvious emergency pause/stop path.
- Support keyboard navigation, readable contrast, scalable text, and clear labels.
- Eye tracking is out of scope.

## Development workflow
1. Read `AGENTS.md`, `PROJECT_SPEC.md`, and `PROGRESS.md` before changing the project whenever they exist.
2. Work only on the phase explicitly assigned by the user.
3. Give a short implementation plan before coding.
4. Divide work into small tasks.
5. After each task, update `PROGRESS.md` and tell the user to commit the changes.
6. Provide complete files, not partial snippets. Keep modules separate and commented.
7. Check current library documentation when unsure about an API. Never invent library functions.
8. Never claim that code works unless it has actually been run. State clearly what the user must test.
9. Explain the main idea behind the code in simple language so the user can defend the design in a university viva.
10. Do not silently expand the scope or implement later phases early.

## Current phase boundaries
- Phase 0: repository foundation, folders, project rules/specification/progress tracking, ignore rules.
- Phase 1: minimal PySide6 application entry point, shared input event model, and HCI planning artefacts.
- Do not implement webcam recognition, speech recognition, game key injection, database behavior, or final UI screens during Phases 0–1.
