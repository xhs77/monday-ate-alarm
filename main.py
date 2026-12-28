"""One-line entry: a funny excuse for the Monday morning disaster.

Reads entry.txt, checks it is a single sentence within the limit,
and writes it verbatim to /output/entry.txt.
"""

import os

MAX_CHARS = 160  # competition limit for this one-line entry


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        line = f.read().strip()
    if not line or "\n" in line:
        raise ValueError("entry must be one non-empty line")
    if not (line[0].isalnum() or line[0] in "'\""):
        raise ValueError(f"entry should start with a word, not {line[0]!r}")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"{len(line)}/{MAX_CHARS}: {line}")


if __name__ == "__main__":
    main()
