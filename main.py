#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — Variant A.

Writes the final 1-star review line to /output/entry.txt first, then
optionally copies it next to the script inside a try/except (the grader
mounts the repo read-only, so the copy must never crash the run).
"""

import os

ENTRY = (
    "1/5 stars. I reported the leaking roof in 2019. Management marked the "
    "ticket 'resolved' without fixing anything, then stopped answering. "
    "Would not recommend."
)


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
