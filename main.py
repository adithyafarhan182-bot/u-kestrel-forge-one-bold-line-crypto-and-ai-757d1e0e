"""One Bold Line: Crypto and AI Predictions for 2027.

The whole entry is a single committed call: autonomous agents stop
being demos with wallets and become economic actors who can lose
their job. A seven-figure treasury makes the claim checkable, vendor
contracts name the mechanism, and dismissal by smart contract is the
twist consensus forecasts about agent payments leave out.
"""

import os

LINE = (
    "In 2027, the first AI agent will own a seven-figure stablecoin "
    "treasury, sign vendor contracts onchain, and be fired by smart "
    "contract for missing its revenue target."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, one line only.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
