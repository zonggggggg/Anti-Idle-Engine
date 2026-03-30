# 🖱️ Session Keeper

A lightweight automation tool that simulates periodic mouse activity to prevent system idle states, screen locks, or automatic logouts.

---

## 📌 Overview

**Session Keeper** is a simple Python script that keeps your system active by performing safe, periodic mouse movements and right-click actions.

It is especially useful in environments with strict inactivity timeouts, ensuring your session remains active without manual interaction.

---

## ⚙️ Features

- ⏱️ Runs at a configurable interval (default: 120 seconds)
- 🖱️ Simulates small mouse movements to avoid detection
- 🛡️ Prevents cursor from getting stuck at screen edges
- 🎯 Automatically resets cursor to center if it reaches unsafe positions
- 🖱️ Performs a right-click action to ensure activity is registered
- ⛔ Press `ESC` anytime to safely stop the script

---

## 🧠 How It Works

1. Detects current mouse position
2. Ensures the cursor is within a safe boundary
3. If near screen edge → resets to center
4. Performs:
   - Small horizontal movement
   - Move back to original position
   - Right-click action
5. Waits for the configured interval
6. Repeats until stopped

---

## 🛠️ Requirements

- Python 3.x
- Required libraries:

```
pip install pyautogui keyboard
```

---

## ▶️ Usage

```
python launch.py
```

### Stop the script:

Press:

```
ESC
```

---

## 🔧 Configuration

You can modify these variables in the script:

```python
MARGIN = 5        # Safe distance from screen edge
MOVE = 1          # Mouse movement distance (pixels)
INTERVAL = 120    # Interval between actions (seconds)
```

---

## ⚠️ Notes

- `pyautogui.FAILSAFE` is disabled to prevent interruption when the mouse reaches screen corners.
- This script performs real mouse actions, so avoid running it while doing precise tasks.
- Some systems or enterprise environments may still detect automated activity.

---

## 🚀 Use Cases

- Preventing system auto-lock
- Keeping remote sessions alive
- Avoiding logout from internal tools
- Maintaining active status in monitored environments

---

## 📄 License

MIT License
