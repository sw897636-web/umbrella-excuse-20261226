"""Write the one-sentence umbrella excuse entry for make.fun.

The entry is the excuse the umbrella itself would give for flipping
inside out in a downpour: shameless, specific, and almost reasonable.
"""

import os
from pathlib import Path

ENTRY = (
    "I saw the puddle, I saw your white sneakers, and I flipped so at "
    "least one of us would have an excuse to go home and change."
)


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main():
    # Gate self-check: UTF-8 text, 1-200 characters, not only white
    # space, and strictly one sentence with no title or list.
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.count(".") + ENTRY.count("!") + ENTRY.count("?") == 1
    assert "\n" not in ENTRY, "entry must be a single line"
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
