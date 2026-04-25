#!/usr/bin/env python3
"""Generate oh-bay-mc.mp4: 6 cards, each played 3 times with 1s gap between repeats.

Layout per card (720x1280 portrait):
  - Minecraft sky gradient bg
  - Stone hotbar header with "OH Bay" title
  - White card with pixel border, sentence text in VT323
  - Card number and emoji deco
  - Bottom: "× N/3" repeat counter
"""

import os
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).parent.parent
OUT_DIR = ROOT / "video_build"
OUT_DIR.mkdir(exist_ok=True)
AUDIO_DIR = ROOT / "src" / "audio"
FINAL = ROOT / "oh-bay-mc.mp4"

W, H = 720, 1280
GAP_S = 1.0
REPEATS = 3

PRESS = str(ROOT / "src" / "fonts" / "PressStart2P.ttf")
VT323 = str(ROOT / "src" / "fonts" / "VT323.ttf")

# Colors (Minecraft palette)
SKY = (135, 206, 235)
SKY_BOTTOM = (184, 229, 242)
STONE = (127, 127, 127)
STONE_DARK = (79, 79, 79)
GOLD = (249, 200, 70)
GOLD_DARK = (181, 138, 42)
DIAMOND = (79, 227, 210)
DIAMOND_DARK = (43, 168, 154)
GRASS = (93, 187, 82)
GRASS_DARK = (61, 138, 53)
REDSTONE = (201, 45, 45)
WHITE = (255, 255, 255)
INK = (43, 33, 24)
SHADOW = (31, 31, 31)
NIGHT = (11, 26, 58)

CARDS = [
    {
        "n": 1,
        "deco": "👋",
        "night": False,
        "lines": ["Hi! I'm Mu Yushu.", "I'm in Class 4, Grade 1."],
    },
    {
        "n": 2,
        "deco": "🧭",
        "night": False,
        "lines": ["Today, come to", "OH Bay with me!"],
    },
    {
        "n": 3,
        "deco": "🎡",
        "night": False,
        "lines": [
            "OH Bay is in Shenzhen,",
            "by the sea.",
            "Look! A big Ferris wheel!",
            "It goes up, up, up",
            "— so high!",
        ],
    },
    {
        "n": 4,
        "deco": "🍎",
        "night": False,
        "lines": [
            "I come here with",
            "Mom and Dad.",
            "We walk. We play.",
            "We eat good food.",
            "Yum, yum, yum!",
        ],
    },
    {
        "n": 5,
        "deco": "🌙",
        "night": True,
        "lines": [
            "At night,",
            "the lights go on.",
            "Red, yellow, blue",
            "— so pretty!",
        ],
    },
    {
        "n": 6,
        "deco": "❤️",
        "night": False,
        "lines": ["I love OH Bay!", "Come and see.", "Bye-bye!"],
    },
]


def draw_pixel_block(d, x, y, w, h, fill, light_inset=8):
    """Minecraft-style block: solid fill + 3D border via lighter top/left, darker bottom/right."""
    d.rectangle([x, y, x + w, y + h], fill=fill)
    # Lighter top/left
    light = tuple(min(255, c + 50) for c in fill)
    dark = tuple(max(0, c - 50) for c in fill)
    d.rectangle([x, y, x + w, y + light_inset], fill=light)
    d.rectangle([x, y, x + light_inset, y + h], fill=light)
    d.rectangle([x, y + h - light_inset, x + w, y + h], fill=dark)
    d.rectangle([x + w - light_inset, y, x + w, y + h], fill=dark)


def draw_text_shadow(d, xy, text, font, fill, shadow_offset=3, shadow_color=SHADOW):
    x, y = xy
    d.text((x + shadow_offset, y + shadow_offset), text, font=font, fill=shadow_color)
    d.text((x, y), text, font=font, fill=fill)


def make_frame(card, repeat_label):
    """Render a single PNG for the card with the given '1/3' style label."""
    img = Image.new("RGB", (W, H), SKY)
    d = ImageDraw.Draw(img)

    # Sky gradient (top -> bottom)
    for y in range(H):
        t = y / H
        r = int(SKY[0] * (1 - t) + SKY_BOTTOM[0] * t)
        g = int(SKY[1] * (1 - t) + SKY_BOTTOM[1] * t)
        b = int(SKY[2] * (1 - t) + SKY_BOTTOM[2] * t)
        d.line([(0, y), (W, y)], fill=(r, g, b))

    # Stone header
    draw_pixel_block(d, 0, 0, W, 90, STONE_DARK, light_inset=6)
    f_title = ImageFont.truetype(PRESS, 36)
    title_x = 30
    # Colored letters: O(gold) H(diamond) space B(grass) a(gold) y(diamond)
    letters = [
        ("O", GOLD),
        ("H", DIAMOND),
        (" ", WHITE),
        ("B", GRASS),
        ("a", GOLD),
        ("y", DIAMOND),
    ]
    cx = title_x
    for ch, color in letters:
        bbox = d.textbbox((0, 0), ch, font=f_title)
        ch_w = bbox[2] - bbox[0]
        # shadow
        d.text((cx + 3, 27 + 3), ch, font=f_title, fill=SHADOW)
        d.text((cx, 27), ch, font=f_title, fill=color)
        cx += ch_w

    # === Card body ===
    card_x, card_y, card_w, card_h = 40, 180, W - 80, H - 320
    bg = NIGHT if card["night"] else WHITE
    text_color = WHITE if card["night"] else INK
    # Drop shadow
    d.rectangle(
        [card_x + 8, card_y + 8, card_x + card_w + 8, card_y + card_h + 8], fill=SHADOW
    )
    # Card
    d.rectangle([card_x, card_y, card_x + card_w, card_y + card_h], fill=bg)
    # 3D border
    border = 6
    light = tuple(min(255, c + 60) for c in bg)
    dark = tuple(max(0, c - 60) for c in bg)
    d.rectangle([card_x, card_y, card_x + card_w, card_y + border], fill=light)
    d.rectangle([card_x, card_y, card_x + border, card_y + card_h], fill=light)
    d.rectangle(
        [card_x, card_y + card_h - border, card_x + card_w, card_y + card_h], fill=dark
    )
    d.rectangle(
        [card_x + card_w - border, card_y, card_x + card_w, card_y + card_h], fill=dark
    )

    # Card number badge (left, overlapping top edge)
    num_size = 70
    num_x, num_y = card_x + 20, card_y - 35
    num_color = GOLD if card["n"] % 2 == 1 else DIAMOND
    draw_pixel_block(d, num_x, num_y, num_size, num_size, num_color, light_inset=6)
    f_num = ImageFont.truetype(PRESS, 32)
    nstr = str(card["n"])
    bb = d.textbbox((0, 0), nstr, font=f_num)
    nw, nh = bb[2] - bb[0], bb[3] - bb[1]
    d.text(
        (num_x + (num_size - nw) // 2, num_y + (num_size - nh) // 2 - 4),
        nstr,
        font=f_num,
        fill=SHADOW,
    )

    # Deco emoji (right of header, overlapping)
    f_emoji = None
    for emoji_path in ["/System/Library/Fonts/Apple Color Emoji.ttc"]:
        if os.path.exists(emoji_path):
            try:
                f_emoji = ImageFont.truetype(emoji_path, 96)
                break
            except Exception:
                pass
    if f_emoji:
        try:
            img.paste_emoji = None  # placeholder
            d.text(
                (card_x + card_w - 110, card_y - 50),
                card["deco"],
                font=f_emoji,
                embedded_color=True,
            )
        except Exception:
            pass

    # Sentence text
    f_sent = ImageFont.truetype(VT323, 56)
    line_h = 70
    total_text_h = len(card["lines"]) * line_h
    text_y = card_y + (card_h - total_text_h) // 2 - 40
    for i, line in enumerate(card["lines"]):
        bb = d.textbbox((0, 0), line, font=f_sent)
        lw = bb[2] - bb[0]
        lx = card_x + (card_w - lw) // 2
        ly = text_y + i * line_h
        if card["night"]:
            d.text((lx + 2, ly + 2), line, font=f_sent, fill=(0, 0, 0))
        d.text((lx, ly), line, font=f_sent, fill=text_color)

    # Repeat counter pill
    f_pill = ImageFont.truetype(PRESS, 22)
    pill_text = repeat_label
    bb = d.textbbox((0, 0), pill_text, font=f_pill)
    pw = bb[2] - bb[0] + 30
    ph = 50
    pill_x = card_x + (card_w - pw) // 2
    pill_y = card_y + card_h - 90
    draw_pixel_block(d, pill_x, pill_y, pw, ph, REDSTONE, light_inset=4)
    d.text((pill_x + 17, pill_y + 14), pill_text, font=f_pill, fill=WHITE)

    # Bottom hint bar (Minecraft hotbar)
    bar_y = H - 110
    draw_pixel_block(d, 0, bar_y, W, 110, (109, 70, 38), light_inset=6)
    f_hint = ImageFont.truetype(PRESS, 18)
    hint = "Listen and repeat! >>"
    bb = d.textbbox((0, 0), hint, font=f_hint)
    hw = bb[2] - bb[0]
    d.text(((W - hw) // 2 + 2, bar_y + 42 + 2), hint, font=f_hint, fill=SHADOW)
    d.text(((W - hw) // 2, bar_y + 42), hint, font=f_hint, fill=GOLD)

    return img


def get_audio_duration(path):
    out = (
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "default=noprint_wrappers=1:nokey=1",
                str(path),
            ]
        )
        .decode()
        .strip()
    )
    return float(out)


def main():
    # Generate base PNG per (card, repeat_index)
    segments = []  # list of (png_path, audio_path_or_silence, duration)
    for card in CARDS:
        idx = card["n"]
        audio = AUDIO_DIR / f"0{idx}.mp3"
        dur = get_audio_duration(audio)
        for r in range(REPEATS):
            label = f"{r + 1}/{REPEATS}"
            png = OUT_DIR / f"card{idx}_r{r + 1}.png"
            make_frame(card, label).save(png)
            segments.append({"png": png, "audio": audio, "dur": dur, "kind": "speak"})
            if r < REPEATS - 1 or idx < len(CARDS):
                # gap between repeats and between cards
                segments.append(
                    {"png": png, "audio": None, "dur": GAP_S, "kind": "gap"}
                )

    # Build per-segment mp4 then concat
    seg_files = []
    for i, seg in enumerate(segments):
        out = OUT_DIR / f"seg_{i:03d}.mp4"
        if seg["audio"]:
            cmd = [
                "ffmpeg",
                "-y",
                "-loop",
                "1",
                "-t",
                f"{seg['dur']:.3f}",
                "-i",
                str(seg["png"]),
                "-i",
                str(seg["audio"]),
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                "-r",
                "30",
                "-vf",
                f"scale={W}:{H}",
                "-c:a",
                "aac",
                "-b:a",
                "128k",
                "-ar",
                "44100",
                "-shortest",
                "-movflags",
                "+faststart",
                "-profile:v",
                "baseline",
                "-level",
                "3.0",
                str(out),
            ]
        else:
            cmd = [
                "ffmpeg",
                "-y",
                "-loop",
                "1",
                "-t",
                f"{seg['dur']:.3f}",
                "-i",
                str(seg["png"]),
                "-f",
                "lavfi",
                "-t",
                f"{seg['dur']:.3f}",
                "-i",
                "anullsrc=channel_layout=stereo:sample_rate=44100",
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                "-r",
                "30",
                "-vf",
                f"scale={W}:{H}",
                "-c:a",
                "aac",
                "-b:a",
                "128k",
                "-ar",
                "44100",
                "-shortest",
                "-movflags",
                "+faststart",
                "-profile:v",
                "baseline",
                "-level",
                "3.0",
                str(out),
            ]
        subprocess.check_call(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        seg_files.append(out)

    # Concat list
    concat_txt = OUT_DIR / "concat.txt"
    with open(concat_txt, "w") as f:
        for p in seg_files:
            f.write(f"file '{p.name}'\n")

    cmd = [
        "ffmpeg",
        "-y",
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        str(concat_txt),
        "-c",
        "copy",
        "-movflags",
        "+faststart",
        str(FINAL),
    ]
    subprocess.check_call(
        cmd, cwd=OUT_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
    )

    print(f"\nDone: {FINAL}")
    print(f"Size: {FINAL.stat().st_size / 1024:.1f} KB")
    print(f"Duration: {get_audio_duration(FINAL):.1f}s")


if __name__ == "__main__":
    main()
