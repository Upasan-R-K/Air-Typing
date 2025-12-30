# Air Typing - Hand Gesture Virtual Keyboard

A professional air typing application using MediaPipe for accurate hand tracking. Type in the air and control your computer with hand gestures.

![Air Typing Demo](https://img.shields.io/badge/Python-3.11-blue) ![MediaPipe](https://img.shields.io/badge/MediaPipe-Latest-green) ![OpenCV](https://img.shields.io/badge/OpenCV-4.8+-red)

<img width="1280" height="755" alt="image" src="https://github.com/user-attachments/assets/de2f74a7-b3c2-4bb0-b145-2a51232ce065" />
<img width="1275" height="754" alt="image" src="https://github.com/user-attachments/assets/aa84f642-eea4-429f-a0c6-42354554d8df" />
<img width="1275" height="750" alt="image" src="https://github.com/user-attachments/assets/9c42bda0-22f6-4144-8725-5a2a0ccb2041" />
<img width="1278" height="761" alt="image" src="https://github.com/user-attachments/assets/7fc0e7ef-4b93-4b93-88ee-623b3262a8a8" />
<img width="1277" height="755" alt="image" src="https://github.com/user-attachments/assets/3049166c-bc5b-416b-a4de-179e14729c69" />



## Features

- ✨ **Accurate Hand Tracking** - MediaPipe-powered finger detection
- ⌨️ **Virtual Keyboard** - Type into any application
- 🖱️ **Mouse Control** - Cursor control and clicking
- 🎯 **Pinch Gestures** - Intuitive finger pinch detection
- 📊 **Visual Feedback** - Real-time pinch strength indicator
- 🎨 **Professional UI** - Clean, modern interface

## Quick Start

### Prerequisites
- Python 3.11 (MediaPipe compatibility)
- Webcam
- Windows OS

### Installation & Setup
```bash
# 1. Clone the repository
git clone https://github.com/Upasan-R-K/Air-Typing.git
cd Air-Typing

# 2. Run automated setup
setup.bat

# 3. Launch application
run.bat
```

## Usage

### Keyboard Mode (Default)
1. Show your hand to the camera
2. **Pinch** index finger and thumb together
3. Move over virtual keys to type
4. Text appears in any active application

### Mouse Mode
- Press **'M'** to switch to mouse mode
- Move index finger to control cursor
- Pinch to click
- Press **'M'** again to return to keyboard

### Controls
- **Pinch** - Type or click
- **M** - Toggle keyboard/mouse mode
- **C** - Clear text
- **Q** - Quit application

## Technical Requirements

- **Python:** 3.11 (required for MediaPipe)
- **Dependencies:** OpenCV, MediaPipe, PyAutoGUI, NumPy
- **Hardware:** Webcam, 4GB+ RAM
- **OS:** Windows (batch scripts provided)

## Architecture

```
Air-Typing/
├── air_typing.py      # Main application
├── setup.bat          # Automated setup script
├── run.bat            # Application launcher
├── requirements.txt   # Python dependencies
├── README.md          # Documentation
└── .gitignore        # Git ignore rules
```

## Development

### Manual Setup
```bash
# Create virtual environment with Python 3.11
py -3.11 -m venv venv311

# Activate environment
venv311\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run application
python air_typing.py
```

### Key Components
- **Hand Detection:** MediaPipe Hands solution
- **Gesture Recognition:** Pinch distance calculation
- **Virtual Keyboard:** OpenCV-based UI rendering
- **System Integration:** PyAutoGUI for typing/clicking

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Python 3.11 not found | Install from [python.org](https://python.org/downloads/) |
| MediaPipe won't install | Ensure Python 3.11 (not 3.14) |
| Camera not working | Close other camera apps |
| Hand not detected | Improve lighting, plain background |

## License

MIT License - Feel free to use and modify.

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

---

**Built with ❤️ using MediaPipe and OpenCV**
