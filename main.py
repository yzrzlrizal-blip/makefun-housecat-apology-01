"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the cat's one-line apology to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Pure Python 3.13 standard library, deterministic:
every run writes the exact same bytes.
"""

import os
import sys

# The apology: one single sentence, 1-200 characters, no trailing newline.
# The cat takes no real blame, offers no repair, and treats the spill as
# the human's fault: the cup was in its sunbeam, the keys looked thirsty,
# and the human was drinking far too slowly anyway.
ENTRY = (
    "I'm sorry your coffee is all over the keyboard, but the cup was in "
    "my sunbeam, the keys looked thirsty, and honestly you were drinking "
    "it far too slowly."
)

MAX_CHARS = 200


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    # The task: the apology must be about the coffee spilled on the keyboard.
    lowered = text.lower()
    if "coffee" not in lowered or "keyboard" not in lowered:
        print("entry must apologise for the coffee on the keyboard",
              file=sys.stderr)
        return 1
    if "sorry" not in lowered and "apolog" not in lowered:
        print("entry must read as an apology", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write to a fresh file, then read it back to prove what was written.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            print("read-back mismatch", file=sys.stderr)
            return 1
    print(f"wrote {len(text.encode('utf-8'))} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
