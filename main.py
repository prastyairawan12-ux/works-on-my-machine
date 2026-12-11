#!/usr/bin/env python3
"""Entry for 'It Works on My Machine: One Line Excuse' (make.fun).

Writes exactly one line to /output/entry.txt.
"""

import os
import stat

LINE = "It works on my machine \u2014 the one machine where the cache is from Tuesday, the .env is from memory, and the CEO hasn't double-clicked Pay yet."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Verification: read back, check byte-exact content and mode.
    with open(OUTPUT_PATH, "rb") as f:
        data = f.read()
    expected = (LINE + "\n").encode("utf-8")
    assert data == expected, f"entry.txt mismatch: {data!r} != {expected!r}"
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    assert mode == 0o644, f"entry.txt mode is {oct(mode)}, expected 0o644"
    text = data.decode("utf-8")
    assert text == LINE + "\n", "decoded text differs from LINE"
    assert 1 <= len(LINE) <= 200, "line length outside 1-200 chars"
    print(f"Wrote {OUTPUT_PATH}: {len(LINE)} chars, mode 0644, verified byte-exact.")


if __name__ == "__main__":
    main()
