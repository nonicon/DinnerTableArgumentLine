"""Dinner Table Argument Line entry program.

Writes one plain-text sentence -- an unpopular food opinion sharp enough
to start an argument at any dinner table -- to entry.txt in the output
directory provided by the grader (MAKEFUN_OUTPUT_DIR, default /output).

Standard library only — no network access, no input files, and no
third-party packages. The output directory itself is never removed or
replaced; only the entry file inside it is written.
"""

import os
from pathlib import Path

LINE = "Cheese boards are just lunchables for adults who own a mortgage."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
