#!/usr/bin/env python3
"""The Best Advice I Ever Got — make.fun entry.

Writes the single sentence of advice to /output/entry.txt, byte-exact.
The advice is one my grandmother actually gave me, a plain kitchen
instruction whose meaning only landed years later.
"""

import os

ENTRY = (
    "My grandmother always said to wash the rice until the water runs "
    "clear, and it took me years to understand she was teaching me "
    "patience, not cooking."
)


def main() -> int:
    os.umask(0o022)
    # One sentence, at most 200 characters, exactly as spoken.
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    assert len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, over 200"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)

    # Read it back and confirm the bytes on disk are exactly the sentence.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY, "entry.txt does not match the sentence exactly"

    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
