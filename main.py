"""The Office One-Liner Open entry.

Writes one deterministic office joke to /output/entry.txt.
Gate: UTF-8 text, 1 to 280 characters, not only white space.
"""

import os

LINE = (
    "The invite said attendance was optional, so I declined — "
    "and got a meeting to discuss my decline."
)


STOCK_PHRASES = ("circling back", "per my last email", "outside the box")


def main() -> None:
    # Gate asserts, mirroring the sealed scorer, plus a freshness guard
    # against the stock phrases the judge brief names.
    assert 1 <= len(LINE) <= 280
    assert LINE.strip() == LINE and "\n" not in LINE
    assert not any(phrase in LINE.lower() for phrase in STOCK_PHRASES)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
