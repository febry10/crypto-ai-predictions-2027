"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction about crypto and AI
in 2027 to /output/entry.txt (1-200 characters, UTF-8, one line).
Python standard library only, deterministic, no network access.
"""

import os

PREDICTION = (
    "By December 2027, AI agents will execute more than half of all trades "
    "on Uniswap, and the single highest-earning wallet on the DEX will be "
    "an agent, not a human."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = PREDICTION.strip()
    assert "\n" not in line, "prediction must be a single line"
    assert 1 <= len(line) <= 200, "prediction must be 1-200 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
