#!/usr/bin/env python3
"""Draw the README images from examples/demo-output.txt. Needs Google Chrome.

  python3 tools/render_images.py [--chrome <path>]
"""
import argparse
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMO = (ROOT / "examples/demo-output.txt").read_text(encoding="utf-8")
RULE = re.search(r"^Rule 2\s+(.*)$", DEMO, re.M)[1]
POSTS = re.findall(r"^P\d+\s+said (\d+%)\s+(.+?)\s{2,}(still up|removed) after (\d+h)", DEMO, re.M)
UP = sum(state == "still up" for _, _, state, _ in POSTS)
THEMES = {
    "light": dict(bg="#F4F5F2", ink="#121512", soft="#5E655E", line="#CFD4CC", hit="#0A7D4F", mark="#BDEBCF", on="#FFFFFF"),
    "dark": dict(bg="#0E1110", ink="#EEF2EC", soft="#9BA39B", line="#323833", hit="#3DD68C", mark="#14523A", on="#0E1110"),
}


def text(x, y, s, size, fill, weight=400, anchor="start"):
    space = -size * 0.03 if size > 40 else 0
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}" font-family="Helvetica Neue, Arial, sans-serif" letter-spacing="{space:.2f}">{s}</text>')


def hero(c):
    left, right = 610, 1216
    out = [text(64, 104, "reddit-skills", 26, c["soft"], 700)]
    for i, line in enumerate(("Find out before", "the moderators", "tell you.")):
        out.append(text(64, 236 + i * 74, line, 66, c["hit"] if i == 2 else c["ink"], 700))
    out += [text(64, 460, "Agent skills that check the rules", 25, c["soft"]),
            text(64, 494, "and learn from removals.", 25, c["soft"])]
    first, rest = RULE.split(", ", 1)
    out += [text(left, 104, "r/example_community, rule 2", 20, c["soft"]),
            f'<rect x="{left - 8}" y="126" width="512" height="42" fill="{c["mark"]}"/>',
            text(left, 158, first + ",", 31, c["ink"], 700), text(left, 200, rest, 31, c["ink"], 700),
            f'<line x1="{left}" x2="{right}" y1="242" y2="242" stroke="{c["line"]}" stroke-width="2"/>']
    for i, (_, title, state, after) in enumerate(POSTS):
        y, up = 290 + i * 48, state == "still up"
        color = c["hit"] if up else c["soft"]
        out += [f'<circle cx="{left + 10}" cy="{y - 7}" r="9" fill="{color if up else c["bg"]}" stroke="{color}" stroke-width="3"/>',
                text(left + 38, y, title, 22, c["ink"] if up else c["soft"]),
                text(right, y, state if up else f"removed, {after}", 20, color, 700, "end")]
    out += [f'<line x1="{left}" x2="{right}" y1="518" y2="518" stroke="{c["line"]}" stroke-width="2"/>',
            text(left, 560, "Lesson: put launches in the Friday thread", 24, c["ink"], 700),
            text(right, 604, "Synthetic demo data", 16, c["soft"], anchor="end")]
    return 1280, 640, "".join(out)


def loop(c):
    chance = POSTS[1][0]
    steps = [("Check", "Rule 2", "quoted, never guessed", "you paste the rules"),
             ("Predict", chance, "chance it stays up", "before you post"),
             ("Post", "You", "post it yourself", "the skills never post"),
             ("Learn", f"{UP}/{len(POSTS)}", "still up after 48 hours", "lessons need your yes")]
    out = []
    for i, (name, big, note, when) in enumerate(steps):
        x = 64 + i * 310
        out += [f'<circle cx="{x + 8}" cy="64" r="8" fill="{c["hit"]}"/>',
                text(x, 114, name, 26, c["ink"], 700), text(x, 196, big, 62, c["hit"] if i == 3 else c["ink"], 700),
                text(x, 238, note, 22, c["ink"]), text(x, 270, when, 20, c["soft"])]
        if i < 3:
            out.append(f'<path d="M{x + 28} 64 H{x + 296}" stroke="{c["line"]}" stroke-width="3"/>'
                       f'<path d="M{x + 286} 56 l10 8 l-10 8" fill="none" stroke="{c["soft"]}" stroke-width="3"/>')
    out.append(f'<path d="M1190 300 V322 Q1190 340 1172 340 H90 Q72 340 72 322 V304" fill="none" stroke="{c["line"]}" stroke-width="3"/>'
               f'<path d="M64 312 l8 -10 l8 10" fill="none" stroke="{c["soft"]}" stroke-width="3"/>'
               f'<rect x="421" y="322" width="420" height="36" fill="{c["bg"]}"/>')
    out.append(text(631, 347, "the next post starts with what this one taught", 20, c["soft"], anchor="middle"))
    out.append(text(1216, 384, "Synthetic demo data", 16, c["soft"], anchor="end"))
    return 1280, 408, "".join(out)


def render(chrome, name, drawing, c, scale=2):
    w, h, body = drawing
    page = (f'<!DOCTYPE html><meta charset="utf-8"><style>*{{margin:0}}svg{{display:block}}</style>'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{c["bg"]}"/>{body}</svg>')
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "page.html"
        src.write_text(page, encoding="utf-8")
        subprocess.run([chrome, "--headless", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp}/profile",
                        f"--force-device-scale-factor={scale}", f"--window-size={w},{h}",
                        f"--screenshot={ROOT / 'assets' / name}", src.as_uri()],
                       check=True, capture_output=True, timeout=60)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chrome", default="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    chrome = ap.parse_args().chrome
    (ROOT / "assets").mkdir(exist_ok=True)
    for theme, colors in THEMES.items():
        render(chrome, f"hero-{theme}.png", hero(colors), colors)
        render(chrome, f"loop-{theme}.png", loop(colors), colors)
    render(chrome, "social-preview.png", hero(THEMES["dark"]), THEMES["dark"], scale=1)
