#!/usr/bin/env python3
"""One-line excuse, spoken by the bed itself (final-round polish).

Variants drafted fresh for this round, and why two lost:
  1. WINNER (below): the bed pleads innocence with a timeline -- it let
     go at 6:30, the sleeper came back twice and whispered like an
     accomplice -- then turns the accusation around in the last clause.
     Petty, relationship-flavoured, one exact time, one named blanket.
  2. "You renewed our lease at 6:30, 6:39 and 6:48, and the blanket is
     just the paperwork you keep signing with your toes." Rejected: the
     lease/paperwork frame is a metaphor doing the work, and three alarm
     times slow the first read before the joke lands.
  3. "Your alarm did its job at 6:30; you negotiated it down to 6:47,
     tucked the blanket under your chin, and now I am the villain for
     honouring the deal." Rejected: clear but flat -- it explains the
     excuse instead of springing a twist, and 'villain' is generic.

Round lesson applied: no travel or office metaphors; the bed talks
plainly, like a wronged partner with receipts, and the sting is last.
"""

import os
import sys

# The scene, beat by beat, so the line is assembled not just stored.
BEATS = {
    "release": "I let you go at 6:30",
    "return": "you came back twice, pulled the blanket to your chin",
    "whisper": "and whispered, 'Nobody has to know'",
    "sting": "so tell me again who's keeping whom?",
}

MAX_CHARS = 280


def build_line() -> str:
    """Join the beats into the bed's single sentence of self-defence."""
    first_half = BEATS["release"] + "; " + BEATS["return"]
    second_half = BEATS["whisper"] + " — " + BEATS["sting"]
    return first_half + " " + second_half


def check_line(line: str) -> None:
    """Refuse anything that is not one short line in the bed's voice."""
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    if not 0 < len(line) <= MAX_CHARS:
        raise SystemExit(f"entry length {len(line)} outside 1..{MAX_CHARS}")
    for needed in ("6:30", "blanket", "Nobody has to know"):
        if needed not in line:
            raise SystemExit(f"missing concrete detail: {needed}")
    if not line.endswith("?"):
        raise SystemExit("the sting must close the line")


BANNED_FRAMES = ("flight", "airport", "lease", "checkout", "boarding")


def audit_beats(line: str) -> None:
    """Every beat appears once, in order, with no metaphor frame."""
    positions = [line.index(BEATS[key]) for key in
                 ("release", "return", "whisper", "sting")]
    if positions != sorted(positions) or len(set(positions)) != 4:
        raise SystemExit("beats out of order or repeated")
    lowered = line.lower()
    for frame in BANNED_FRAMES:
        if frame in lowered:
            raise SystemExit(f"metaphor frame crept back in: {frame}")
    if not 20 <= len(line.split()) <= 40:
        raise SystemExit("line drifted outside the tight 20..40 words")


def save_entry(line: str) -> None:
    """Write entry.txt into the grader output dir when one is named."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    with open(path, encoding="utf-8") as fh:
        stored = fh.read()
    if stored != line + "\n":
        raise SystemExit("stored entry does not match the printed line")


def main() -> int:
    line = build_line()
    check_line(line)
    audit_beats(line)
    save_entry(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
