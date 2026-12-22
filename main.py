"""Left on Read, One Sentence: Your Funniest Excuse.

Writes one sentence to entry.txt in $MAKEFUN_OUTPUT_DIR (default /output),
then reads it back and checks the gate: a single line of 1 to 240 characters.
"""

import os

LINE = (
    "Sorry — I answered yours perfectly in my head while panic-clearing 2,847 "
    "unread messages, and my brain stamped it DONE and clocked out before my "
    "thumbs got the memo."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    with open(path, encoding="utf-8") as handle:
        text = handle.read().strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 240, f"entry must be 1-240 characters, got {len(text)}"
    print(f"{len(text)} characters: {text}")


if __name__ == "__main__":
    main()
