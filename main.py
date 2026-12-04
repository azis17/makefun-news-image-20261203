"""Entry program for the make.fun bounty news-image-20261203.

Copies the pre-rendered front-page image (entry.png, in this same
directory) to the output directory as entry.png.

Deterministic: the program performs a plain byte-for-byte copy, so
every run produces identical output bytes. It uses only the Python
standard library and needs no network access.
"""

import os
import shutil
from pathlib import Path

ENTRY_FILENAME = "entry.png"


def main():
    here = Path(__file__).resolve().parent
    source = here / ENTRY_FILENAME
    # Fail loudly instead of writing a partial or empty output.
    if not source.is_file():
        raise FileNotFoundError(f"missing entry image next to main.py: {source}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Byte-for-byte copy: no timestamps, no randomness, no re-encoding,
    # so repeated runs always produce identical output bytes.
    shutil.copyfile(source, out_dir / ENTRY_FILENAME)


if __name__ == "__main__":
    main()
