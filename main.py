"""Late Line, Big Laugh — entry program.

Writes a single funny excuse for being late to work (1-140
characters) to ``<MAKEFUN_OUTPUT_DIR>/entry.txt``. Deterministic:
the same line is written on every run. Only the Python standard
library is used, and the program writes only into the output
directory given by the MAKEFUN_OUTPUT_DIR environment variable
(falling back to /output).
"""

import os

LATE_LINE = "Sorry I'm late — I stopped to help a stranger change a tyre, and it turned out to be my own car."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LATE_LINE + "\n")


if __name__ == "__main__":
    main()
