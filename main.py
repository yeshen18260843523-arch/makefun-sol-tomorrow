"""SOL Tomorrow: The Sharpest One-Line Call — entry program.

Writes one sentence (1-160 chars, UTF-8, single line) with a SOL/USD price
call and one catalyst to /output/entry.txt.
Falls back to ./entry.txt when /output does not exist (local runs).
"""

import os

SENTENCE = (
    "SOL punches through $63.30 to $65 tomorrow — a 6% oversold bounce "
    "off a triple-defended $58.60 floor squeezes shorts who chased the weekly flush."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 160, f"sentence length {len(SENTENCE)} out of range"
    assert "\n" not in SENTENCE
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
