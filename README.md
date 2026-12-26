# naman-eye-image (Python + Pygame + OpenCV)

A monochrome ASCII art video renderer inspired by the viral blinking eyes animation. It converts video frames into ASCII characters using the exact symbol ramp ` .:-=+*#%@`, with anti-flicker contrast normalization and a smooth scatter-to-face particle intro animation.

## 📁 Project Structure

```text
naman-eye-image/
│
├── assets/
│   ├── eyes.mp4              # Close-up blinking eyes video (demo auto-generated)
│   └── music.mp3             # Optional background music
│
├── myenv/                    # Python virtual environment
│
├── config.py                 # Symbols, resolution, font size and intro settings
├── ascii_processor.py        # OpenCV video-to-ASCII processing engine
├── generate_demo_eyes.py     # Built-in blinking eyes demo generator
├── main.py                   # Pygame renderer and particle intro animation
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation
```

## ⚙️ Installation & Setup

### 1. Clone or open the project

Navigate to the project directory:

```powershell
cd D:\------\naman-eye-image
```

### 2. Create a virtual environment

```powershell
py -3.12 -m venv myenv
```

### 3. Activate the virtual environment

```powershell
.\myenv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Run the application

```powershell
python main.py
```

The application will automatically generate a demo blinking eyes video if `assets/eyes.mp4` is not available.

## 🎮 Keyboard Controls

| Key | Action |
|---|---|
| `ESC` or `Q` | Quit application |
| `F` | Toggle Fullscreen / Windowed mode |
| `SPACE` | Pause / Resume animation |
| `R` | Replay particle scatter-to-face intro |

## 🎬 Use Your Own Video

You can easily replace the default demo video with your own blinking eyes footage.

1. Select a close-up video of blinking eyes.
2. Rename the video to `eyes.mp4`.
3. Place it inside the `assets/` directory.
4. Run the application again.

```text
assets/
└── eyes.mp4
```

The application will automatically process your video and render it as animated ASCII art.

## 🎵 Add Background Music (Optional)

1. Select an MP3 audio file.
2. Rename it to `music.mp3`.
3. Place it inside the `assets/` directory.

```text
assets/
├── eyes.mp4
└── music.mp3
```

Background music will start automatically when the application launches.

## ✨ Key Features

- **Real-time ASCII Rendering:** Converts video frames into ASCII characters.
- **Custom Character Ramp:** Uses ` .:-=+*#%@` for monochrome rendering.
- **Anti-Flicker Processing:** Contrast normalization for smoother frame transitions.
- **Particle Intro Animation:** ASCII characters scatter across the screen and assemble into the eyes.
- **Fullscreen Support:** Enjoy the animation in fullscreen or windowed mode.
- **Custom Video Support:** Replace the default demo with your own video.
- **Optional Background Music:** Add an MP3 soundtrack.
- **Automatic Demo Generation:** Generates sample blinking eyes footage when no input video exists.

## 🛠️ Technologies Used

- Python
- Pygame
- OpenCV
- NumPy

## 👨‍💻 Author

**Ashveen Kumar Verma**

GitHub: [github.com/Ashveenk200](https://github.com/Ashveenk200)

---

*Built with Python, creativity, and ASCII characters.*