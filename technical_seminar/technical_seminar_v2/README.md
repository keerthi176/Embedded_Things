# From MCU to Product — Embedded Systems Workshop

Seminar materials for third-year engineering students. The content moves from embedded-system fundamentals through firmware execution models, processor architecture, signals and control, and an industrial refrigeration case study. The refrigeration project details are left as presenter-fillable fields; no processor, sensor, actuator, or implementation detail has been guessed.

## Files

- `Embedded_Systems_Workshop.pptx` — editable 46-slide PowerPoint with native vector protocol diagrams.
- `index.html` — self-contained webpage presentation with keyboard/touch navigation, PID slider demonstration, signal explorer, interactive UART/I²C/SPI/CAN transaction model, knowledge check, team timer, full-screen mode (`F`), and presenter mode (`N`).
- `Presenter_Guide.md` — talk sequence, slide cues, activity timing, and project placeholders.
- `refrigeration_case_study_notes.md` — case-study narrative scaffold with a verification checklist.
- `team_activity_worksheet.md` — printable five-team design challenge.
- `quiz_answer_key.md` — suggested answers and reasoning.
- `tool_reference.md` — tools named in the plan, grouped by engineering task.
- `communication_protocols.md` — protocol concepts, message sequences, troubleshooting, and lab prompts.
- `build_presentation.ps1` — regenerates the PowerPoint using Windows PowerShell; no external package is needed.

## Run the webpage presentation

Open `index.html` in a current browser. It has no runtime or network dependencies and works from a local file after download. Use the on-screen arrows, left/right arrow keys, Page Up/Page Down, Home/End, or swipe on touch screens. Press `F` for full screen and `N` for the presenter panel. On the protocol lab slide, edit the payload/address/baud/mode/IDs, then start and step through the message. The PID and protocol timing illustrations are teaching models, not validated models of the real refrigeration plant or target hardware.

## Rebuild the PowerPoint

From this folder in Windows PowerShell:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\build_presentation.ps1
```

The script creates `Embedded_Systems_Workshop.pptx` beside itself.

## Suggested session

For a 90–120 minute session, allow roughly 45–55 minutes for the seminar, 15 minutes for the five-team challenge, 10–15 minutes for debugging and quiz discussion, and the remainder for questions and demonstrations. Adjust to the class level and verified project evidence.

## Accuracy boundary

Architecture diagrams and numerical interactions in the slides are teaching aids. Replace bracketed placeholders in the presenter materials with verified project information. Clearly label simulation, bench prototype, and deployed hardware separately. Confirm tool support against the exact target part and tool release before presenting it as used or compatible.
