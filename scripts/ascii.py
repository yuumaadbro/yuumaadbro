#!/usr/bin/env python3
"""Turn a profile picture into coloured ASCII. Needs Pillow; run only when the picture changes.

    python3 scripts/ascii.py avatar.png   ->  assets/ascii.json
"""
import json
import pathlib
import sys

from PIL import Image

COLS, ROWS = 76, 40
RAMP = ".:;i1tfLCG08@"

img = Image.open(sys.argv[1]).convert("RGB").resize((COLS, ROWS), Image.BOX)
rows = []
for y in range(ROWS):
    row = []
    for x in range(COLS):
        r, g, b = img.getpixel((x, y))
        if b - r > 6:  # the slate background is the only blue-leaning area
            row.append([" ", ""])
            continue
        lum = (0.3 * r + 0.59 * g + 0.11 * b) / 255
        t = min(1, (lum / 0.66) ** 0.75)
        char = RAMP[round(t * (len(RAMP) - 1))]
        # Lift the shadows so dark hair and cloak still read on a dark terminal.
        gain = (0.30 + 0.70 * t) / max(lum, 0.06) * 0.80
        rgb = [min(255, int(c * gain) // 20 * 20 + 10) for c in (r, g, b)]
        row.append([char, "#%02x%02x%02x" % tuple(rgb)])
    rows.append(row)

out = pathlib.Path(__file__).parent.parent / "assets" / "ascii.json"
# Stored as runs of [text, colour] to keep the file small.
runs = []
for row in rows:
    line = []
    for char, colour in row:
        if line and line[-1][1] == colour:
            line[-1][0] += char
        else:
            line.append([char, colour])
    runs.append(line)
out.write_text(json.dumps(runs, separators=(",", ":")) + "\n")
print("\n".join("".join(c for c, _ in row) for row in rows))
