#!/usr/bin/env python3
"""Backup renderer for simple text-and-picture videos when no video framework is available.

Needs ffmpeg and Pillow. Copy this file into content/<slug>/edit/, change the block below, then:
  python3 simple_video.py            writes final.mp4
Everything on screen comes from SHOTS, so a change of timing or wording is one edit.
"""
from __future__ import annotations

import subprocess
import sys
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

# ---- change this block (colours and font from design.md) ----
W, H, FPS = 1080, 1920, 30
BACKGROUND, TEXT, ACCENT = "#101418", "#FFFFFF", "#FFC857"
FONTS = ["/System/Library/Fonts/STHeiti Medium.ttc",                      # macOS, has Chinese
         "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",           # Linux, has Chinese
         "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]          # Linux, no Chinese
VOICE = None                      # e.g. "voice.wav"; shots must last at least as long
OUT = "final.mp4"
SHOTS = [                         # seconds, headline, smaller line, picture or None
    (2.5, "Your hook goes here", "", None),
    (3.0, "One point per shot", "中文字幕都可以自動換行", None),
    (2.5, "One clear next step", "yoursite.com", None),
]
# --------------------------------------------------------------

LEFT, RIGHT = int(W * .08), int(W * .86)       # right edge and bottom fifth stay clear for app buttons


@lru_cache(None)
def font(size: int) -> ImageFont.FreeTypeFont:
    path = next((f for f in FONTS if Path(f).exists()), None)
    if not path:
        sys.exit("No font found: add a font file path to FONTS")
    return ImageFont.truetype(path, size)


@lru_cache(None)
def picture(path: str) -> Image.Image:
    # 10% larger than the frame, so the slow push-in never shows an edge
    return ImageOps.fit(ImageOps.exif_transpose(Image.open(path)).convert("RGB"), (W * 11 // 10, H * 11 // 10))


def wrap(text: str, size: int) -> list[str]:
    """Break at spaces for Latin text and between characters for Chinese."""
    words, word = [], ""
    for c in text:
        if ord(c) > 0x2E7F:
            words += [word, c]
            word = ""
        else:
            word += c
            if c == " ":
                words.append(word)
                word = ""
    lines = [""]
    for w in [*words, word]:
        if lines[-1] and font(size).getlength((lines[-1] + w).rstrip()) > RIGHT - LEFT:
            if w and w in "，。！？、：；）」』":     # never start a line with closing punctuation
                lines[-1] += w
                continue
            lines.append("")
        lines[-1] += w
    return [x.strip() for x in lines if x.strip()]


def frame(shot: tuple, u: float, seconds: float) -> Image.Image:
    _, headline, small, image = shot
    if image:
        p, z = picture(image), 1 - .09 * u
        w, h = p.width * z, p.height * z
        box = ((p.width - w) / 2, (p.height - h) / 2, (p.width + w) / 2, (p.height + h) / 2)
        im = p.resize((W, H), Image.Resampling.BILINEAR, box=box)
        im = Image.blend(im, Image.new("RGB", (W, H), BACKGROUND), .45)
    else:
        im = Image.new("RGB", (W, H), BACKGROUND)
    d = ImageDraw.Draw(im)
    ease = min(1, seconds / .3)
    y = int(H * .32) + int(40 * (1 - ease) ** 2)
    d.rectangle((LEFT, y - 40, LEFT + int(160 * ease), y - 28), fill=ACCENT)
    for text, size, colour in ((headline, W // 10, TEXT), (small, W // 19, ACCENT)):
        for line in wrap(text, size):
            d.text((LEFT, y), line, font=font(size), fill=colour)
            y += int(size * 1.3)
        y += 24
    if y > H * .8:
        sys.exit(f"Too much text in shot: {headline!r}")
    return im


def main() -> None:
    # cut points are rounded from the running total, so rounding never adds up
    cuts, total = [0], 0.0
    for shot in SHOTS:
        total += shot[0]
        cuts.append(round(total * FPS))
    length = cuts[-1] / FPS
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if VOICE:
        voice = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                               "-of", "csv=p=0", VOICE]))
        if voice > length + .05:
            sys.exit(f"Voice lasts {voice:.2f}s but the shots only {length:.2f}s")
        cmd += ["-i", VOICE, "-af", "apad", "-c:a", "aac", "-b:a", "192k"]
    cmd += ["-t", f"{length:.4f}", "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", OUT]
    out = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    assert out.stdin
    for shot, start, end in zip(SHOTS, cuts, cuts[1:]):
        for n in range(end - start):
            out.stdin.write(frame(shot, n / (end - start), n / FPS).tobytes())
    out.stdin.close()
    if out.wait():
        sys.exit("ffmpeg failed")
    starts = ", ".join(f"{c / FPS:.2f}" for c in cuts[:-1])
    print(f"{OUT}: {length:.2f}s, shots start at {starts}")


if __name__ == "__main__":
    main()
