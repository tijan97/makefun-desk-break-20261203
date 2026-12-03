#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan entry writer (stdlib only).

Writes the plan to /output/entry.txt (or MAKEFUN_OUTPUT_DIR / OUTPUT_DIR).
Gate: UTF-8 text, 1-1000 characters.
"""

import os

ENTRY = """Seven-Day Desk-Break Plan: 5 min a day, no equipment. One day per workday, mid-morning or mid-afternoon, standing by your desk. Move slowly, never bounce or force a stretch; stop any move that hurts.
Day 1 - Neck & shoulders: chin tucks x10 (3-sec hold); shoulder rolls x10 each way; ear-to-shoulder stretch, 15 sec a side.
Day 2 - Eyes & breath: look 20 ft away for 20 sec, x5; slow blinks x10; box breathing 4-4-4-4, x4 rounds.
Day 3 - Back & posture: seated twist, 20 sec a side; chair cat-cow x8; shoulder-blade squeeze 5 sec, x10.
Day 4 - Hips & legs: march in place 1 min; hip circles x10 each way; seated knee lifts x10 a leg; calf raises x15.
Day 5 - Wrists & hands: prayer stretch 15 sec; wrist circles x10 each way; finger spreads, 5-sec hold, x10.
Day 6 - Full reset: slow neck rolls x5 each way; side bend 15 sec a side; breathe in 4, out 6, x6; gaze far away 30 sec.
Day 7 - Your pick: repeat your favourite day, then sit tall: feet flat, screen at eye level, shoulders relaxed."""


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
