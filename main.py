#!/usr/bin/env python3
"""One-Line Roast: The Gadget You Use Every Day.

Writes a single original roast line to the path in OUTPUT_PATH
(default /output/entry.txt). Deterministic: no input, no network,
no randomness, no secrets -- the same line every run.
"""

import os

LINE = (
    "My phone's battery saver only wakes up at 5%, "
    "like a lifeguard who arrives after I've already drowned."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
