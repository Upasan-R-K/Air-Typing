# Air Typing with MediaPipe

A hand-tracking air typing application using MediaPipe for accurate finger detection.

## Quick Start

### Step 1: Install Python 3.11

Download and install Python 3.11 from: https://www.python.org/downloads/

**Important:** Check "Add Python to PATH" during installation.

### Step 2: Run Setup

Double-click `setup.bat` or run:
```bash
setup.bat
```

This will:
- Create a virtual environment with Python 3.11
- Install all dependencies (OpenCV, MediaPipe, PyAutoGUI, NumPy)

### Step 3: Run the App

Double-click `run.bat` or run:
```bash
run.bat
```

## How to Use

### Keyboard Mode (Default)
1. Show your hand to the camera
2. **Pinch** your index finger and thumb together
3. Move your pinched fingers over a key
4. The key will be **typed into any active application**!

**Important:** Click on the application where you want to type (Notepad, Word, browser, etc.) before using the air keyboard. The text will be typed there!

### Mouse Mode (Press 'm')
1. Move your index finger to control the cursor
2. **Pinch** to click
3. Press 'm' to return to keyboard mode

### New Features
- ✨ **Types into any application** - Works with Notepad, Word, browsers, etc.
- 🎨 **Beautiful UI** - Clean, modern keyboard design
- 📊 **Pinch strength indicator** - Visual feedback bar
- ⌨️ **Better keyboard layout** - Includes SPACE, BACKSPACE, ENTER
- 💫 **Smooth animations** - Key press highlights

## Controls

- **Pinch** (index + thumb) - Type or click
- **m** - Switch between keyboard and mouse mode
- **c** - Clear typed text
- **q** - Quit application

## Features

- ✅ Accurate hand tracking with MediaPipe
- ✅ Virtual keyboard with numbers and letters
- ✅ Mouse control mode
- ✅ Pinch gesture detection
- ✅ Real-time visual feedback
- ✅ Smooth cursor movement

## Tips for Best Results

1. **Good Lighting** - Ensure your room is well-lit
2. **Clear Background** - Plain backgrounds work best
3. **Distance** - Stay 1-2 feet from the camera
4. **Pinch Clearly** - Make deliberate pinch gestures
5. **One Hand** - Use one hand for best tracking

## Troubleshooting

### Python 3.11 not found
- Make sure Python 3.11 is installed
- Check "Add Python to PATH" was selected during installation
- Restart your terminal/computer

### MediaPipe won't install
- Make sure you're using Python 3.11 (not 3.14)
- Run: `py -3.11 --version` to verify
- Try: `python -m pip install --upgrade pip`

### Camera not working
- Close other apps using the camera
- Check camera permissions
- Try unplugging and replugging (if external)

### Hand not detected
- Improve lighting
- Move closer to camera
- Make sure your whole hand is visible
- Try a plain background

## Requirements

- Python 3.11
- Webcam
- Windows (batch files provided)

## Manual Installation

If the batch files don't work:

```bash
# Create virtual environment
py -3.11 -m venv venv311

# Activate it
venv311\Scripts\activate

# Install dependencies
pip install opencv-python mediapipe pyautogui numpy

# Run the app
python air_typing.py
```

## Why Python 3.11?

MediaPipe doesn't support Python 3.14 yet. Python 3.11 is the latest version with full MediaPipe support.

Enjoy your air typing experience! 🎉
