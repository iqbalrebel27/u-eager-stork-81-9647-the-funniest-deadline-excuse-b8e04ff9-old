"""The Funniest Deadline Excuse entry: one line, at most 120 characters.

Writes the excuse in excuse.txt to /output/entry.txt (or $OUTPUT_DIR).
The joke: the laptop picks 4:59 p.m. — one minute before the deadline —
to install its "important improvements", and the deadline is spent
watching a progress bar instead of working.
"""

import os

ENTRY_FILE = "excuse.txt"


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, ENTRY_FILE), encoding="utf-8") as f:
        text = f.read().strip()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
