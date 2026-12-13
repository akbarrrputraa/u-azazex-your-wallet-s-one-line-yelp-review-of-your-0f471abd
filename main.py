"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes a single-line Yelp-style review, in the wallet's own tired
first-person voice, to /output/entry.txt (falling back to a local
output/ folder when /output is not writable, e.g. on a dev machine).
"""

import os

# Final review: two stars (one is pity), a Yelp verdict on the folding,
# the receipts in the middle, and a "would not return" sting reworded
# for something that gets carried. 180 characters, one line.
REVIEW = (
    "★★☆☆☆ Great folding, terrible management: rent became a 2:13am "
    "$64 light-up keyboard, a gym-app 'free trial' billing since "
    "March, and gas-station sushi. Would not be carried again."
)


def output_path():
    """Return where the entry text should be written."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    line = REVIEW.strip()
    assert 1 <= len(line) <= 199, f"review must be 1-199 chars, got {len(line)}"
    assert "\n" not in line, "review must be a single line"
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
