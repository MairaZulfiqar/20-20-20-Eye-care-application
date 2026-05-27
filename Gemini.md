# LLM Prompt Blueprint: 20-20-20 Eye Care App

This document contains a structured set of instructions and specifications that can be fed into an AI model (like Gemini) to recreate the 20-20-20 Eye Care application.

---

## The Prompt

Copy and paste the prompt below to recreate this application in a single run:

```text
Create a Python script (`eye_care.py`) implementing a 20-20-20 eye care reminder application. 
The application must adhere to the following requirements:

### 1. Technology Constraints
- **Language**: Python 3.x.
- **Dependencies**: Use ONLY the Python Standard Library (e.g., `tkinter`, `winsound`, `argparse`, `sys`). Do not require any external package installations (`pip install`).
- **Platform**: Must be optimized for Windows (using `winsound` for alerts), but write import guards to prevent crashes if run on other OS.

### 2. Modern Design & Styling
- **Theme**: Premium dark mode styling (using a palette like Catppuccin Mocha: background `#1e1e2e`, panel surface `#313244`, primary text `#cdd6f4`, blue accent `#89b4fa`, green accent `#a6e3a1`, and red accent `#f38ba8`).
- **Typography**: Clean modern fonts (e.g., "Segoe UI" or "Helvetica").
- **Animations/Effects**: Add subtle visual feedback (hover colors) on interactive elements like buttons.

### 3. Application Components & Windows
- **Dashboard (Main Window)**:
  - Size: ~400x280, non-resizable.
  - Displays application title, status ("Timer Active" or "Timer Paused"), and a large countdown text formatted as `MM:SS` (e.g., `20:00`).
  - Control Buttons:
    - **Pause/Resume**: Toggles the countdown.
    - **Skip to Break**: Immediately triggers the break.
- **Break Overlay (Modal Window)**:
  - Automatically pops up centered on screen when the countdown reaches zero.
  - Must stay on top of other windows (`-topmost` attribute) and capture application focus.
  - Large title: "LOOK AWAY!".
  - Subtext reminding the user to look 20 feet away at something.
  - Large centered countdown showing remaining break seconds (e.g. starting from `20`).
  - Includes a **Skip Break** button.
  - Automatically closes when the countdown reaches 0 and resets the main work timer.

### 4. Audio Reminders
- Play a gentle system chime at the start of a break (e.g., Windows "SystemNotification").
- Play a success system chime at the completion of a break (e.g., Windows "SystemAsterisk").
- Include fallback error-handling to prevent crashes if chimes fail.

### 5. Command-Line Arguments
Support the following command line arguments via `argparse`:
- `--test` or `-t`: Runs the app in testing mode (10 seconds of work, 5 seconds of break).
- `--silent` or `-s`: Mutes all audio notification sounds.

Ensure your code is clean, well-commented, thread-safe (utilizing Tkinter's `.after()` loop instead of raw multi-threading for timers to prevent GUI crashes), and exits cleanly when the user closes the main dashboard.
```

---

## Technical Architecture Reference

When recreating the app, follow this code design:

- **State Management**: Track state variables `time_left`, `is_running`, and reference to `break_window`.
- **Timer Execution**: Use Tkinter's native `root.after(1000, tick)` method to update counts once per second. Avoid standard `time.sleep()` which blocks the GUI main loop.
- **Sound Alerts**: Use `winsound.PlaySound` with flags `SND_ALIAS | SND_ASYNC` so playing sounds does not freeze the GUI.
- **Graceful Shutdown**: Intercept window delete events (`WM_DELETE_WINDOW`) to clean up the break overlay and destroy the main root frame.
