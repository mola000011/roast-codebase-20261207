"""One Line, No Mercy: Roast Your Codebase.

Writes the single roast line to /output/entry.txt for the judge.
Stdlib only, no network, no input files.
"""

import os

LINE = (
    "Our codebase has three auth systems, two truths, and one TODO "
    "from 2019 holding the database together like a sticky note on a dam."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, cap is 180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
