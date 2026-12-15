"""Why the morning slipped, told in one breath.

Running this drops that lone sentence into entry.txt inside
whatever destination the caller names, defaulting to /output.
"""

import os
from pathlib import Path

LINE = (
    "The valet, Tomas, parked my car at 8:09, lost the ticket, "
    "found three identical cars, and let the owners vote on "
    "which was mine; it came in second, so I walked."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
