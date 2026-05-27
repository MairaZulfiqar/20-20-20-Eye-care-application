# 20-20-20 Eye Care App

A lightweight, premium-styled desktop application designed to prevent eye strain by implementing the popular **20-20-20 rule**. 

The 20-20-20 rule suggests that every **20 minutes**, you should look at something **20 feet away** for at least **20 seconds** to give your eyes a much-needed break from digital screens.

---

## Features

- **Modern & Elegant Theme**: Styled with a dark Catppuccin Mocha color palette that is easy on the eyes.
- **On-Top Countdown Alert**: When it's time for a break, a modal overlay pops up, stays on top of other windows, and displays a 20-second countdown.
- **Audio Chimes**: Uses standard system audio notifications to signal the start and end of your eye breaks.
- **Control Center**: A simple dashboard displaying the time remaining until your next break, with buttons to pause/resume the timer or manually trigger a break.
- **Command Line Flags**: Supports manual testing and silent mode using command-line arguments.

---

## Installation

The application runs on standard Python 3.x and relies entirely on built-in libraries (`tkinter`, `winsound`, `argparse`). **No external dependencies or package installations are required.**

Simply download/clone this repository to your local machine.

---

## Usage

Navigate to the project directory in your terminal and run the script:

### 1. Standard Mode
Runs the reminder every 20 minutes (1200 seconds) with a 20-second break:
```bash
python eye_care.py
```

### 2. Test Mode
Runs the reminder with reduced timers (10-second active interval, 5-second break) to quickly verify the window behavior and audio notifications:
```bash
python eye_care.py --test
```
*Alternatively, you can use the short flag:*
```bash
python eye_care.py -t
```

### 3. Silent Mode
Launches the app without playing any start or end chime sounds:
```bash
python eye_care.py --silent
```
*Alternatively, you can use the short flag:*
```bash
python eye_care.py -s
```

---

## How It Works

1. **Dashboard Active**: While you work, the main dashboard shows a countdown timer ticking down from `20:00`. You can pause it at any time or force an early break by clicking **Skip to Break**.
2. **Break Triggered**: When the timer reaches `00:00`, a chime plays and a modal window overlays the center of your screen.
3. **Break Action**: Look away from your screen towards an object at least 20 feet away. The window displays a 20-second visual countdown.
4. **Resuming Work**: Once the 20 seconds are up, a completion chime plays, the overlay closes automatically, and the 20-minute countdown starts again. You can also skip the break early by clicking **Skip Break**.
