#!/usr/bin/env python3
"""Draw the news-image entry: a one-page newspaper front page summing up
Saturday 5 December 2026. Deterministic: no network, no clock, no randomness.
Run: python3 generate.py  ->  writes entry.png (1024x1024, < 1 MiB).
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 28, 40)
NAVY = (20, 33, 61)
RED = (178, 34, 34)
GOLD = (176, 141, 87)
GREY = (90, 96, 104)
RULE = (200, 192, 175)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
F_BOLD = lambda s: ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", s)
F_REG = lambda s: ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, lines, font, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


# ---------- masthead ----------
d.rectangle([0, 0, W, 112], fill=NAVY)
d.text((36, 26), "THE WORLD IN ONE IMAGE", font=F_BOLD(52), fill=(255, 255, 255))
d.text((36, 82), "Saturday, December 5, 2026", font=F_REG(22), fill=(205, 210, 220))
d.rectangle([0, 112, W, 118], fill=GOLD)

# ---------- lead story: Ukraine ----------
x, y = 36, 140
d.text((x, y), "UKRAINE  •  LEAD STORY", font=F_BOLD(22), fill=RED)
y += 34
headline = "Russian overnight strikes kill at least 12 across Ukraine"
y = text_block(x, y, wrap(headline, F_BOLD(44), W - 72), F_BOLD(44), INK, 52)
y += 8
summary = ("123 drones and 25 missiles hit cities overnight; four were killed in Kyiv, "
           "and a key dam near Kharkiv was damaged.")
y = text_block(x, y, wrap(summary, F_REG(24), W - 72), F_REG(24), GREY, 32)
y += 14
d.line([36, y, W - 36, y], fill=RULE, width=2)
y += 18

# ---------- grid: 2 cols x 3 rows ----------
stories = [
    ("PAKISTAN", (150, 60, 60), "Reko Diq mine siege ends",
     "Eight hostages dead, all seven gunmen killed; 1,000 staff evacuated."),
    ("UNITED STATES", (30, 90, 160), "Fort Hood shooter executed",
     "Nidal Hasan put to death by firing squad — the U.S. military's first execution in over 60 years."),
    ("CHINA", (176, 141, 87), "Tunnel truck fire kills 26",
     "A truck fire in a highway tunnel in Fujian province kills at least 26 people."),
    ("RUSSIA", (90, 96, 104), "Blast at Sarov nuclear centre",
     "Five killed in an explosion at a nuclear research centre; no radiation release reported."),
    ("THE GULF", (20, 120, 110), "F-16 down near Hormuz",
     "A U.S. fighter jet crashes near the Strait of Hormuz; the pilot is rescued. Iran claims five tankers hit."),
    ("SPACE", (90, 60, 140), "China samples an asteroid",
     "Tianwen-2 collects material from asteroid Kamo'oalewa — the smallest body ever sampled. Samples return in 2027."),
]
col_w = (W - 72 - 28) // 2
row_h = 172
for i, (kicker, color, head, summ) in enumerate(stories):
    cx = 36 + (i % 2) * (col_w + 28)
    cy = y + (i // 2) * row_h
    d.rectangle([cx, cy + 4, cx + 10, cy + 26], fill=color)
    d.text((cx + 20, cy), kicker, font=F_BOLD(19), fill=color)
    hy = text_block(cx, cy + 30, wrap(head, F_BOLD(25), col_w), F_BOLD(25), INK, 31)
    text_block(cx, hy + 4, wrap(summ, F_REG(19), col_w), F_REG(19), GREY, 25)
    if i % 2 == 0:
        d.line([cx + col_w + 14, cy, cx + col_w + 14, cy + row_h - 24], fill=RULE, width=1)

y = y + 3 * row_h - 6
d.line([36, y, W - 36, y], fill=RULE, width=2)
y += 16

# ---------- also strip + footer ----------
d.text((36, y), "ALSO:", font=F_BOLD(20), fill=RED)
also = ("Markets slide — Nasdaq −2.4%  •  Cognition raises $3B+ at $78B  •  "
        "Waltz named White House press secretary")
y = text_block(108, y, wrap(also, F_REG(20), W - 144), F_REG(20), INK, 27)
y += 14
d.line([36, y, W - 36, y], fill=RULE, width=2)
y += 12
d.text((36, y), "Six stories that defined the day  •  Sources: Reuters, BBC, AP", font=F_REG(18), fill=GREY)

img.save("entry.png", format="PNG")
print("wrote entry.png", img.size)
