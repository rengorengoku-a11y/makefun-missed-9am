"""Write the one-line excuse entry to the judge's output file.

Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
not only white space. The harness may redirect the output directory
with MAKEFUN_OUTPUT_DIR for local testing.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I missed 9: I was in the ER while my son sneezed a Lego "
    "out of his nose at 9:31, then tried to keep it."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip()
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
