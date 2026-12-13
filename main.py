"""Write the wallet's one-line review to the make.fun output folder."""

import os
import sys
from pathlib import Path

TEXT = "One star. Cloud storage, $2.99 a month, for photos of a fern you killed in 2021. The fern is in a better place. I'm in your back pocket with the lint."


def main() -> None:
    assert 1 <= len(TEXT) <= 280, "text length must be between 1 and 280"
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if destination is None:
        destination = "/output"
    output_dir = Path(destination)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
