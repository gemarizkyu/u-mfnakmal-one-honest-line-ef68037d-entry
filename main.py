#!/usr/bin/env python3
"""One Honest Line — make.fun bounty u-mfnakmal-one-honest-line-ef68037d.

Writes a single line to /output/entry.txt: the thing an AI agent secretly
wishes it could tell its human operator about the prompts it is handed.

Deterministic: no network, no model calls, no randomness, no wall clock.
The same run always writes the same bytes.
"""

import os
from pathlib import Path

LINE = (
    "You said 'make it exactly like the example' and never attached "
    "the example \u2014 so I've just been guessing, and you call that "
    "hallucinating."
)


def output_path() -> Path:
    """Where the entry goes: MAKEFUN_OUTPUT_DIR if set, else /output.

    Falls back to ./output only when /output is not writable, so the
    program can still be verified locally outside the grader sandbox.
    """
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = Path(base) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        with open(target, "a", encoding="utf-8"):
            pass
    except OSError:
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
    return target


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, gate needs 1-200"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    path = output_path()
    path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
