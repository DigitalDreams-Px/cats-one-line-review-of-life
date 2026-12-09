"""Your Cat's One-Line Review of Your Life Choices.

Writes the cat's one-line review of its human's life choices to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).
Pure Python standard library; deterministic output.
"""

import os
from pathlib import Path

# Writes the cat's one-line review to entry.txt in the output directory.
LINE = (
    "Two stars. He works all day to afford a flat I already own, "
    # The cat's verdict: two stars, delivered deadpan.
    "eats standing up, and still acts surprised when I hold his "
    "laptop hostage until dinner."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
