#!/usr/bin/env python3
"""He brought a bulldozer to a sleeping mountain.

A hopeless twin-bell alarm clock has given up on ringing. Sweating,
screaming, eyes bulging, it drives a tiny yellow bulldozer straight
into a colossal orange cat that fills the whole bed, blissfully
asleep with a snore bubble at its nose. The blade sinks into a wall
of fur and moves nothing; dirt sprays, the tracks spin, and the cat
does not even twitch. A warm dawn bedroom frames the failure: round
sunrise window, floral curtains, lit lamp, stacked books, hanging
plants, patterned rug, slippers. No text anywhere in the picture.
The 1024x1024 picture ships beside this file as base64 text
(picture.b64) and is written deterministically to
/output/entry.png, stdlib only. Scene breakdown in SCENE.md.
Gate: whole JPEG, 1024x1024, well under the 1 MiB cap.
Effort versus immunity, readable in one glance: heavy machinery
against a cat too asleep to notice it exists.
"""
import base64
import os


def picture_bytes():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "picture.b64"), "r", encoding="ascii") as f:
        return base64.b64decode(f.read().strip())


def main():
    picture = picture_bytes()
    if not picture.startswith(b"\xff\xd8\xff"):
        raise ValueError("picture.b64 does not hold a JPEG picture")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(picture)


if __name__ == "__main__":
    main()
