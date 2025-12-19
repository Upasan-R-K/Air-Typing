# Setup Instructions for Air Typing with MediaPipe

## Step 1: Install Python 3.11

### Download Python 3.11:
1. Go to: https://www.python.org/downloads/
2. Download **Python 3.11.9** (latest 3.11 version)
3. Run the installer
4. ✅ **IMPORTANT:** Check "Add Python 3.11 to PATH"
5. Click "Install Now"

### Verify Installation:
Open a new terminal and run:
```bash
py -3.11 --version
```
Should show: `Python 3.11.x`

---

## Step 2: Create Virtual Environment with Python 3.11

In your project folder, run:

```bash
py -3.11 -m venv venv311
```

---

## Step 3: Activate the Virtual Environment

```bash
venv311\Scripts\activate
```

You should see `(venv311)` in your terminal.

---

## Step 4: Install Dependencies

```bash
pip install opencv-python mediapipe pyautogui numpy
```

---

## Step 5: Run the Air Typing App

```bash
python air_typing.py
```

---

## Quick Commands Reference

### Activate environment:
```bash
venv311\Scripts\activate
```

### Deactivate environment:
```bash
deactivate
```

### Run the app:
```bash
python air_typing.py
```

---

## Alternative: Use the Batch File

I'll create a `run.bat` file that does everything automatically:
- Activates the virtual environment
- Runs the app

Just double-click `run.bat` to start!

---

## Troubleshooting

**If `py -3.11` doesn't work:**
- Make sure Python 3.11 is installed
- Try: `python3.11 --version`
- Or use the full path: `C:\Users\YourName\AppData\Local\Programs\Python\Python311\python.exe`

**If MediaPipe still won't install:**
- Make sure you're in the virtual environment (see `(venv311)`)
- Update pip: `python -m pip install --upgrade pip`
- Try again: `pip install mediapipe`
