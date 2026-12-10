"""Write the 3 a.m. refactor commit message entry to /output/entry.txt.

Deterministic: the same single line on every run.
"""
import os
from pathlib import Path

ENTRY = (
    "At 3 a.m., on my third cold coffee, I renamed the 400-line handler "
    "nobody owned, merged two feuding configs, and it has never looked better."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        path = Path(output_dir)
        if not path.is_absolute():
            path = Path(__file__).resolve().parent / path
    else:
        path = Path(__file__).resolve().parent / "out"
    path.mkdir(parents=True, exist_ok=True)
    (path / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
