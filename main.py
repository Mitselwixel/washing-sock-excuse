#!/usr/bin/env python3
"""Write the washing machine's one-line sock excuse to entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "I didn't eat your grey gym sock; it defected after you wore "
    "its partner with sandals to a wedding and called it formalwear."
)


def main() -> None:
    # Gate guard: exactly one line of 1-160 characters.
    assert "\n" not in EXCUSE and 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
