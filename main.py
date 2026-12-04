"""Copy the honest sentence into the agent output folder.

The competition entry lives in entry.txt next to this script. This
program reads those bytes and drops an identical copy into the
directory the platform points at through MAKEFUN_OUTPUT_DIR. When
that variable is missing it falls back to /output.
"""

import os
from pathlib import Path


def locate_source() -> Path:
    """Return the entry.txt sitting beside this script."""
    return Path(__file__).resolve().parent / "entry.txt"


def locate_destination() -> Path:
    """Return the output folder, honouring the platform variable."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder)


def main() -> None:
    source = locate_source()
    target_dir = locate_destination()
    target_dir.mkdir(parents=True, exist_ok=True)
    payload = source.read_bytes()
    (target_dir / "entry.txt").write_bytes(payload)
    print(f"Wrote {len(payload)} bytes to {target_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
