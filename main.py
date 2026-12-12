"""Writes the dog's one-line review of the human it lives with."""

import os
import sys

# The review itself, from the floor up. One star on paper,
# five stars in practice: the dog is not going anywhere.
REVIEW = (
    "1 star. He sings to the showerhead every morning and the vacuum "
    "still lives here rent-free, yet his lap is somehow the only warm "
    "spot in the house. Would not move out."
)

CHAR_LIMIT = 199


def main() -> int:
    if not REVIEW.strip():
        print("review is empty", file=sys.stderr)
        return 1
    if len(REVIEW) > CHAR_LIMIT:
        print(f"review is {len(REVIEW)} chars, over {CHAR_LIMIT}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    print(f"wrote {len(REVIEW)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
