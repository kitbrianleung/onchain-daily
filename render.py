#!/usr/bin/env python3
"""Render an Onchain Daily brief (written by Muse) into Instagram media.

No LLM, no network, no API keys. Muse does the research and writing and
hands this script a brief JSON; this script only draws.

Brief shape (see examples/example-brief.json):
{
  "franchise": "One number",
  "kicker": "ONCHAIN DAILY",
  "slides": [                      # carousel (1080x1350) and/or reel scenes
    {"headline": "...", "body": "...", "footer": "..."}
  ],
  "caption": "..."
}

Outputs in --out: slide-01.jpg ... , cover.jpg, and reel.mp4 (1080x1920,
each slide held ~4s with a slow zoom) when ffmpeg is available.
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BG = (10, 14, 24)
PANEL = (18, 26, 44)
INK = (240, 244, 255)
MUTED = (150, 164, 196)
ACCENT = (64, 224, 178)
WARN = (255, 196, 64)

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
]
FONT_REGULAR = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
]


def font(size, bold=True):
    for path in FONT_CANDIDATES if bold else FONT_REGULAR:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_width):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_slide(slide, brief, size, index, total):
    w, h = size
    img = Image.new("RGB", size, BG)
    d = ImageDraw.Draw(img)
    margin = int(w * 0.08)
    # accent bar + kicker / franchise
    d.rectangle([margin, int(h * 0.055), margin + int(w * 0.10),
                 int(h * 0.055) + max(8, h // 160)], fill=ACCENT)
    kicker = (brief.get("kicker") or "ONCHAIN DAILY").upper()
    franchise = (brief.get("franchise") or "").upper()
    d.text((margin, int(h * 0.075)), kicker, font=font(int(w * 0.034)),
           fill=MUTED)
    if franchise:
        tw = d.textlength(franchise, font=font(int(w * 0.034)))
        d.text((w - margin - tw, int(h * 0.075)), franchise,
               font=font(int(w * 0.034)), fill=ACCENT)

    y = int(h * 0.27)
    headline = slide.get("headline", "")
    # shrink headline until it fits in ~5 lines
    for size_px in range(int(w * 0.105), int(w * 0.05), -6):
        fnt = font(size_px)
        lines = wrap(d, headline, fnt, w - 2 * margin)
        if len(lines) <= 5:
            break
    for line in lines:
        d.text((margin, y), line, font=fnt, fill=INK)
        y += int(size_px * 1.12)

    body = slide.get("body", "")
    if body:
        y += int(h * 0.035)
        bf = font(int(w * 0.042), bold=False)
        for para in body.split("\n"):
            for line in wrap(d, para, bf, w - 2 * margin):
                d.text((margin, y), line, font=bf, fill=(205, 215, 238))
                y += int(w * 0.042 * 1.45)
            y += int(h * 0.012)

    footer = slide.get("footer") or "@onchain_daily_wrap"
    d.text((margin, h - int(h * 0.075)), footer,
           font=font(int(w * 0.032), bold=False), fill=MUTED)
    if total > 1:
        label = f"{index + 1}/{total}"
        tw = d.textlength(label, font=font(int(w * 0.032)))
        d.text((w - margin - tw, h - int(h * 0.075)), label,
               font=font(int(w * 0.032)), fill=MUTED)
    return img


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("brief")
    ap.add_argument("--out", default="out")
    ap.add_argument("--seconds-per-slide", type=float, default=4.0)
    args = ap.parse_args()

    brief = json.loads(Path(args.brief).read_text())
    slides = brief.get("slides") or []
    if not slides:
        sys.exit("brief has no slides")
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    for i, slide in enumerate(slides):
        img = draw_slide(slide, brief, (1080, 1350), i, len(slides))
        img.save(out / f"slide-{i + 1:02d}.jpg", quality=92)
    cover = draw_slide(slides[0], brief, (1080, 1920), 0, len(slides))
    cover.save(out / "cover.jpg", quality=92)
    print(f"wrote {len(slides)} carousel slide(s) + cover.jpg to {out}/")

    if shutil.which("ffmpeg"):
        frames = out / "reel-frames"
        frames.mkdir(exist_ok=True)
        for i, slide in enumerate(slides):
            draw_slide(slide, brief, (1080, 1920), i, len(slides)).save(
                frames / f"frame-{i + 1:02d}.jpg", quality=92)
        # one still per slide, slow zoom, silent stereo track for IG
        inputs, filters = [], []
        for i in range(len(slides)):
            inputs += ["-loop", "1", "-t", str(args.seconds_per_slide),
                       "-i", str(frames / f"frame-{i + 1:02d}.jpg")]
            # static slide (zoompan is far too slow on small CPUs); the
            # hook text carries the motion via slide changes every ~4s
            filters.append(f"[{i}:v]fps=30,format=yuv420p[v{i}]")
        concat = "".join(f"[v{i}]" for i in range(len(slides)))
        filters.append(f"{concat}concat=n={len(slides)}:v=1:a=0[vout]")
        cmd = ["ffmpeg", "-y", *inputs,
               "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
               "-filter_complex", ";".join(filters),
               "-map", "[vout]", "-map", f"{len(slides)}:a", "-shortest",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
               "-pix_fmt", "yuv420p",
               "-c:a", "aac", str(out / "reel.mp4")]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0:
            print(f"wrote {out}/reel.mp4")
        else:
            print("ffmpeg failed; carousel/cover still usable\n" + r.stderr[-800:])
    else:
        print("ffmpeg not found; skipped reel.mp4")
    if brief.get("caption"):
        (out / "caption.txt").write_text(brief["caption"])
        print(f"wrote {out}/caption.txt")


if __name__ == "__main__":
    main()
