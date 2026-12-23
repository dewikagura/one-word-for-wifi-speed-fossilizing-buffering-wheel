# One word for the Wi-Fi speed right now, plus a short note.
# The connection is measured on a geological clock: the buffering
# wheel has been spinning long enough to raise grandchildren.

import os
from pathlib import Path

ENTRY = "Fossilizing: My buffering wheel raised my grandchildren."


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
