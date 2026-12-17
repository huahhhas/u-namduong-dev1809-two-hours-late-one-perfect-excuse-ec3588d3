"""Two Hours Late, One Perfect Excuse.

Writes one short text to the boss after oversleeping by two hours:
the dreamt morning routine that made the brain think the day was
already done. 25 words, well under the 180-character gate.
"""

import os

TEXT = (
    "Sorry boss, just woke up two hours late: I dreamed I'd showered, "
    "commuted, and survived our meeting, so my brain clocked me in. "
    "Leaving now!"
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
