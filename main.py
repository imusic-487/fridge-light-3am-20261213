"""Your Fridge Light Saw Everything at 3 A.M.

Writes one deadpan line, spoken by the fridge light, to entry.txt in
$MAKEFUN_OUTPUT_DIR (falling back to a repo-relative output/ directory
only if that write fails).
"""

import os
from pathlib import Path

LINE = (
    "3 a.m.: he's eating cold lasagna from the tray, mumbling "
    "'just evening it out.' At breakfast he'll blame the cat, who slept "
    "on my warm motor all night."
)


def write_entry() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
