#!/usr/bin/env python3
"""Draw the audience mountain for one script. Standard library only.

Usage: python3 audience_chart.py input.json output.svg   (or output.html)

input.json:
{
  "title": "Name of the script",
  "level": 3,
  "labels": {"5": "...", "4": "...", "3": "...", "2": "...", "1": "..."},
  "verdict": "One or two plain sentences."
}
Level 5 is the exact person the creator wants. Level 1 is everyone.
"""
import html
import json
import sys

NAMES = {5: "Exact fit", 4: "Nearly there", 3: "Getting going", 2: "Just curious", 1: "Everyone"}
COLORS = {5: "#ff8a33", 4: "#d98a5c", 3: "#7f93b5", 2: "#4f6896", 1: "#364c7a"}
W, CX, TOP, ROW, GAP, HALF = 900, 250, 96, 74, 6, 210


def wrap(text, width, limit):
    lines, cur = [], ""
    for word in str(text).split():
        if cur and len(cur) + 1 + len(word) > width:
            lines.append(cur)
            cur = word
        else:
            cur = (cur + " " + word).strip()
    lines.append(cur)
    if len(lines) > limit:
        lines = lines[:limit]
        lines[-1] = lines[-1][: width - 3].rstrip() + "..."
    return lines


def text(x, y, s, size, fill, weight=400, anchor="start"):
    return (f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}">{html.escape(s)}</text>')


def draw(data):
    level = data.get("level")
    if type(level) is not int or level not in NAMES:
        sys.exit("level must be one whole number from 1 to 5")
    labels = {int(k): v for k, v in data.get("labels", {}).items()}
    missing = [n for n in NAMES if not str(labels.get(n, "")).strip()]
    if missing:
        sys.exit(f"missing labels for levels: {missing}")
    verdict = wrap(data.get("verdict", ""), 100, 3)
    bottom = TOP + 5 * ROW
    height = bottom + 48 + 22 * len(verdict)
    title = wrap(data.get("title", "Your script"), 60, 1)[0]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="{W}" height="{height}" '
           f'role="img" aria-label="Audience mountain, level {level} of 5: {NAMES[level]}" '
           'font-family="Inter, Arial, Helvetica, sans-serif">',
           f'<rect width="{W}" height="{height}" rx="16" fill="#101e4a"/>',
           text(32, 42, "Who this script attracts", 22, "#ffffff", 700),
           text(32, 66, title, 14, "#b9c4de")]
    for n in range(5, 0, -1):
        i = 5 - n
        y1, y2 = TOP + i * ROW, TOP + (i + 1) * ROW - GAP
        h1, h2 = HALF * (y1 - TOP) / (5 * ROW), HALF * (y2 - TOP) / (5 * ROW)
        on = n == level
        stroke = ' stroke="#ffffff" stroke-width="4" stroke-linejoin="round"' if on else ""
        out.append(f'<polygon points="{CX-h1:.1f},{y1} {CX+h1:.1f},{y1} {CX+h2:.1f},{y2} {CX-h2:.1f},{y2}" '
                   f'fill="{COLORS[n]}"{stroke}/>')
        mid = (y1 + y2) / 2
        out.append(text(CX, mid + (14 if n == 5 else 7), str(n), 20, "#101e4a" if n > 2 else "#ffffff", 700, "middle"))
        out.append(f'<line x1="{CX+(h1+h2)/2+10:.0f}" y1="{mid:.0f}" x2="482" y2="{mid:.0f}" stroke="#3a4f86"/>')
        if on:
            out.append(f'<rect x="484" y="{y1}" width="392" height="{y2-y1}" rx="10" fill="#ffffff" fill-opacity="0.12"/>')
        lines = wrap(labels[n], 50, 2)
        y = mid - 9 * len(lines) + 4
        out.append(text(498, y, NAMES[n] + ("  ◀ your script" if on else ""), 14, "#ff8a33" if on else "#ffffff", 700))
        for j, line in enumerate(lines):
            out.append(text(498, y + 18 * (j + 1), line, 14, "#dbe3f5"))
    for j, line in enumerate(verdict):
        out.append(text(32, bottom + 34 + 22 * j, line, 15, "#ffffff"))
    return "".join(out) + "</svg>"


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        svg = draw(json.load(f))
    if sys.argv[2].endswith(".html"):
        svg = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
               '<meta name="viewport" content="width=device-width, initial-scale=1"><title>Audience chart</title>'
               "<style>body{margin:0;padding:16px;background:#0b1536}svg{display:block;width:100%;max-width:900px;"
               f"height:auto;margin:auto}}</style></head><body>{svg}</body></html>")
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        f.write(svg)
    print("saved", sys.argv[2])


if __name__ == "__main__":
    main()
