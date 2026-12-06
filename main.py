"""One-sentence Moon restaurant review entry.

Writes the review to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os

REVIEW = (
    "The dining room is a silent grey plain where the spacesuited waiter served "
    "my soup cold because it boiled off in the vacuum, yet with Earth rising "
    "over the crater rim like the house special, I paid the $4,000 bill smiling."
)

if __name__ == "__main__":
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")
    print("wrote", os.path.join(out_dir, "entry.txt"), len(REVIEW), "chars")
