"""Write the wallet's one-line review to the make.fun output folder."""

import os
import sys
from pathlib import Path

TEXT = "One star. Cloud storage, $2.99 a month, for photos of a fern you killed in 2021. The fern is in a better place. I'm in your back pocket with the lint."

OUTPUT_DIR_VARS = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")


def resolve_output_dir() -> Path:
    for name in OUTPUT_DIR_VARS:
        destination = os.environ.get(name)
        if destination:
            return Path(destination)
    return Path("/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280, "text length must be between 1 and 280"
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
