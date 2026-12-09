"""Write the funniest excuse for missing a deadline, in a single sentence (max 140 characters), to /output/entry.txt.

Specific, unexpected and sayable out loud: the deadline stayed put, I drifted."""

import os

LINE = "The deadline didn't move, I did — in the opposite direction, at a very relaxed pace, for three days."

MAX_CHARS = 140


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
