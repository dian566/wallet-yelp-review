"""Your Wallet's One-Line Yelp Review of Your Spending — make.fun entry.

Writes one Yelp-style review line, in a tired wallet's own voice
rating the person who keeps emptying it, to /output/entry.txt.
"""

import os

ENTRY = (
    "★★☆☆☆ Sweet owner, awful tenant: he sits on me eight hours, "
    "stuffs me with expired coupons, then at 2:13 a.m. spends my "
    "last $47 on a ramen hoodie while his gym app renews, "
    "unopened since March."
)


def validate(entry: str) -> None:
    # Gate: UTF-8 text of 1 to 199 characters, not only white space,
    # on a single line.
    assert 1 <= len(entry) <= 199, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be only white space"
    assert "\n" not in entry, "entry must be a single line"
    # Brief: star-rating energy up front — a five-star scale with at
    # least one filled star — and the wallet's own specifics: a
    # concrete amount and a forgotten subscription.
    rating = entry.split(" ", 1)[0]
    assert len(rating) == 5 and set(rating) <= {"★", "☆"}, (
        "entry must open with a star rating"
    )
    assert 1 <= rating.count("★") <= 5, "rating must be one to five stars"
    assert "$" in entry, "entry needs a concrete amount"
    assert "unopened since" in entry, "entry needs the forgotten subscription"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
