#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse.

Writes the entry sentence to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set). The brief: one
sentence, a funny excuse for leaving a message on read, judged
head-to-head on funny excuse, sharp turn, believable reason,
originality, and clean shareable wording. Eight candidates were
drafted in CANDIDATES.md; the answered-in-my-head line won for its
believable core, the 2,847 unread messages, and the brain stamping
it DONE before the thumbs got the memo.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry — I answered yours perfectly in my head while "
    "panic-clearing 2,847 unread messages, and my brain stamped "
    "it DONE and clocked out before my thumbs got the memo."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")

    written = target.read_text(encoding="utf-8").strip()
    assert written == ENTRY
    assert "\n" not in written
    assert 1 <= len(written) <= 240, len(written)
    print(f"{len(written)} characters: {written}")


if __name__ == "__main__":
    main()
