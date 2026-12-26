"""Configuration settings for the naman-eye-image renderer."""

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Input media paths
VIDEO_PATH = os.path.join(BASE_DIR, "assets", "eyes.mp4")
MUSIC_PATH = os.path.join(BASE_DIR, "assets", "music.mp3")

# Exact dark-to-bright ASCII symbol ramp seen in the video:
# Space for deepest black (pupils/lashes), up to #%@ for bright skin/highlights
ASCII_CHARS = " .:-=+*#%@"

# Grid & typography settings
COLS = 200                 # Horizontal ASCII resolution (higher = sharper, 130-180 ideal)
FONT_NAME = "Consolas"     # Fallback monospace fonts handled automatically
FONT_SIZE = 10             # Character height in pixels
CELL_W = 7                 # Monospace cell width in pixels (updated from actual font metrics)
CELL_H = 12                # Monospace cell height in pixels (updated from actual font metrics)

# Display & animation settings
FULLSCREEN = False          # Press 'F' anytime to toggle fullscreen/windowed
TARGET_FPS = 30            # Playback FPS (matches source video if available)
BG_COLOR = (0, 0, 0)       # Pure black background
TEXT_COLOR = (245, 245, 245)  # Crisp off-white symbols

# Particle scatter-to-face intro animation
ENABLE_INTRO = True
INTRO_DURATION = 2.4       # Seconds for scattered symbols to assemble into the face
INTRO_HOLD = 0.25          # Brief pause before video playback starts
