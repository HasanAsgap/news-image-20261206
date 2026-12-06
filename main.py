"""news-image-20261206: copy the built front-page image to the output directory.

Reads entry.png from this repository's root and writes it, byte for byte, to
<output>/entry.png, where <output> is MAKEFUN_OUTPUT_DIR when set and /output
otherwise. Python 3.13 standard library only; no network; deterministic.
"""

import os
import shutil
import sys


def resolve_output_dir() -> str:
    """Return the output directory: MAKEFUN_OUTPUT_DIR when set, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
