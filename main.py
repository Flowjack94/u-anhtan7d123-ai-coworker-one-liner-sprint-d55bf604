#!/usr/bin/env python3
"""Entry for the make.fun bounty "AI Coworker One-Liner Sprint".

Writes a single one-liner about working with an AI coworker to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when set).
"""

import os

ENTRY = "My AI coworker never takes lunch, never calls in sick, and still needs me to approve its typos."


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 120):
        raise SystemExit(f"entry must be 1-120 characters, got {len(text)}")
    if text.strip() != text or "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line, no surrounding whitespace")
    text.encode("utf-8")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
