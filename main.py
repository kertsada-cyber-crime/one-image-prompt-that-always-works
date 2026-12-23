"""One Image Prompt That Always Works — make.fun entry.

Writes a two-line text to /output/entry.txt:
  line 1 — a reusable image-generation prompt (works for many subjects)
  line 2 — the one concrete visual detail the prompt forces

Gate: the whole file must be 1-140 UTF-8 characters, exactly two lines,
no trailing newline.
"""

import os
import sys

LINE1 = "Photograph of [subject], afternoon window light, dust motes drifting, 50mm lens, shallow depth of field, no text"
LINE2 = "dust motes in window light"

ENTRY = LINE1 + "\n" + LINE2

BANNED = (
    "beautiful",
    "stunning",
    "realistic",
    "highly detailed",
    "8k",
    "masterpiece",
)


def main() -> None:
    if len(ENTRY) > 140:
        raise SystemExit(f"entry too long: {len(ENTRY)} chars (max 140)")
    if len(ENTRY.split("\n")) != 2:
        raise SystemExit("entry must be exactly two lines")
    lowered = ENTRY.lower()
    for word in BANNED:
        if word in lowered:
            raise SystemExit(f"banned generic quality word present: {word}")
    if not ENTRY.strip():
        raise SystemExit("entry is empty")

    out = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
