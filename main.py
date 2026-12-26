

import os
import sys
import math
import random
import pygame
import numpy as np

from config import (
    VIDEO_PATH,
    MUSIC_PATH,
    ASCII_CHARS,
    COLS,
    FONT_NAME,
    FONT_SIZE,
    FULLSCREEN,
    TARGET_FPS,
    BG_COLOR,
    TEXT_COLOR,
    ENABLE_INTRO,
    INTRO_DURATION,
    INTRO_HOLD,
)
from ascii_processor import load_video_frames
from generate_demo_eyes import generate_demo_video


def ease_out_cubic(t: float) -> float:
    return 1.0 - (1.0 - t) ** 3


def init_font(font_size: int):
    """Load a crisp monospace font and return (font, cell_w, cell_h)."""
    preferred = [FONT_NAME, "Consolas", "Courier New", "DejaVu Sans Mono", "Menlo", "monospace"]
    font = None
    for name in preferred:
        matched = pygame.font.match_font(name)
        if matched:
            font = pygame.font.Font(matched, font_size)
            break
    if font is None:
        font = pygame.font.SysFont(None, font_size)

    cell_w, cell_h = font.size("@")
    return font, max(1, cell_w), max(1, cell_h)


def prerender_glyphs(font: pygame.font.Font):
    """Pre-render every ASCII symbol once for fast 30-60 FPS blitting."""
    glyphs = []
    for ch in ASCII_CHARS:
        if ch == " ":
            glyphs.append(None)
        else:
            surf = font.render(ch, True, TEXT_COLOR)
            glyphs.append(surf)
    return glyphs


def build_intro_particles(first_frame: np.ndarray, offset_x: int, offset_y: int,
                          cell_w: int, cell_h: int, screen_w: int, screen_h: int):
    """Create scattered start positions for every non-space symbol in frame 0."""
    rows, cols = first_frame.shape
    particles = []
    for r in range(rows):
        ty = offset_y + r * cell_h
        row_data = first_frame[r]
        for c in range(cols):
            idx = int(row_data[c])
            if idx == 0:
                continue
            tx = offset_x + c * cell_w
            sx = random.uniform(-screen_w * 0.05, screen_w * 1.05)
            sy = random.uniform(-screen_h * 0.05, screen_h * 1.05)
            delay = random.uniform(0.0, 0.28)
            particles.append((sx, sy, tx, ty, idx, delay))
    return particles


def render_ascii_frame(surface: pygame.Surface, frame_indices: np.ndarray,
                       glyphs: list, offset_x: int, offset_y: int,
                       cell_w: int, cell_h: int):
    """Blit an entire ASCII frame onto the Pygame surface."""
    surface.fill(BG_COLOR)
    rows, cols = frame_indices.shape
    blits = []
    for r in range(rows):
        y = offset_y + r * cell_h
        row_data = frame_indices[r]
        for c in range(cols):
            glyph = glyphs[row_data[c]]
            if glyph is not None:
                blits.append((glyph, (offset_x + c * cell_w, y)))
    surface.blits(blits)


def try_start_music(music_path: str):
    """Play optional background audio if assets/music.mp3 exists."""
    if not os.path.exists(music_path):
        return
    try:
        pygame.mixer.init()
        pygame.mixer.music.load(music_path)
        pygame.mixer.music.play(-1)
    except Exception as exc:
        print(f"Note: Could not play music ({exc})")


def main():
    if not os.path.exists(VIDEO_PATH):
        print(f"'{VIDEO_PATH}' not found — generating a built-in blinking eyes demo video...")
        generate_demo_video(VIDEO_PATH)

    pygame.init()
    info = pygame.display.Info()
    screen_w, screen_h = info.current_w, info.current_h

    is_fullscreen = FULLSCREEN
    if is_fullscreen:
        screen = pygame.display.set_mode((screen_w, screen_h), pygame.FULLSCREEN | pygame.DOUBLEBUF)
    else:
        screen_w, screen_h = min(1280, screen_w - 80), min(720, screen_h - 80)
        screen = pygame.display.set_mode((screen_w, screen_h), pygame.RESIZABLE | pygame.DOUBLEBUF)

    pygame.display.set_caption("naman-eye-image")

    font, cell_w, cell_h = init_font(FONT_SIZE)
    desired_cell_w = max(5, screen_w // COLS)
    if desired_cell_w != cell_w:
        scaled_size = max(8, int(FONT_SIZE * (desired_cell_w / cell_w)))
        font, cell_w, cell_h = init_font(scaled_size)

    print("Loading and processing video frames...")
    ascii_frames, rows, source_fps = load_video_frames(VIDEO_PATH, COLS, cell_w, cell_h)
    glyphs = prerender_glyphs(font)
    fps = source_fps if source_fps else TARGET_FPS

    grid_w = COLS * cell_w
    grid_h = rows * cell_h
    offset_x = (screen_w - grid_w) // 2
    offset_y = (screen_h - grid_h) // 2

    particles = build_intro_particles(
        ascii_frames[0], offset_x, offset_y, cell_w, cell_h, screen_w, screen_h
    )
    in_intro = ENABLE_INTRO
    intro_elapsed = 0.0

    try_start_music(MUSIC_PATH)

    clock = pygame.time.Clock()
    frame_idx = 0
    frame_accum = 0.0
    frame_duration = 1.0 / fps
    paused = False
    running = True

    while running:
        dt = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE, pygame.K_q):
                    running = False
                elif event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_r:
                    in_intro = True
                    intro_elapsed = 0.0
                    frame_idx = 0
                    particles = build_intro_particles(
                        ascii_frames[0], offset_x, offset_y, cell_w, cell_h, screen_w, screen_h
                    )
                elif event.key == pygame.K_f:
                    is_fullscreen = not is_fullscreen
                    if is_fullscreen:
                        screen_w, screen_h = info.current_w, info.current_h
                        screen = pygame.display.set_mode(
                            (screen_w, screen_h), pygame.FULLSCREEN | pygame.DOUBLEBUF
                        )
                    else:
                        screen_w, screen_h = min(1280, info.current_w - 80), min(720, info.current_h - 80)
                        screen = pygame.display.set_mode(
                            (screen_w, screen_h), pygame.RESIZABLE | pygame.DOUBLEBUF
                        )
                    offset_x = (screen_w - grid_w) // 2
                    offset_y = (screen_h - grid_h) // 2
            elif event.type == pygame.VIDEORESIZE and not is_fullscreen:
                screen_w, screen_h = event.w, event.h
                screen = pygame.display.set_mode((screen_w, screen_h), pygame.RESIZABLE | pygame.DOUBLEBUF)
                offset_x = (screen_w - grid_w) // 2
                offset_y = (screen_h - grid_h) // 2

        if in_intro:
            if not paused:
                intro_elapsed += dt
            screen.fill(BG_COLOR)
            blits = []
            for sx, sy, tx, ty, idx, delay in particles:
                local_t = (intro_elapsed - delay) / max(0.01, INTRO_DURATION - delay)
                local_t = max(0.0, min(1.0, local_t))
                eased = ease_out_cubic(local_t)
                x = sx + (tx - sx) * eased
                y = sy + (ty - sy) * eased
                blits.append((glyphs[idx], (int(x), int(y))))
            screen.blits(blits)

            if intro_elapsed >= INTRO_DURATION + INTRO_HOLD:
                in_intro = False
                frame_idx = 0
                frame_accum = 0.0
        else:
            if not paused:
                frame_accum += dt
                while frame_accum >= frame_duration:
                    frame_accum -= frame_duration
                    frame_idx = (frame_idx + 1) % len(ascii_frames)

            render_ascii_frame(
                screen, ascii_frames[frame_idx], glyphs, offset_x, offset_y, cell_w, cell_h
            )

        pygame.display.flip()

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()
