"""Write the fixed competition entry to the requested output directory."""

import os
from pathlib import Path


ENTRY_TEXT = (
    "One star. Breathtaking oceans, but the locals pave paradise for parking "
    "and charge the view rent."
)


def main():
    """Create entry.txt without adding a trailing newline."""
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    entry_path = Path(output_dir) / "entry.txt"
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
