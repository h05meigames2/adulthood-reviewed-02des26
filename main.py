"""Adulthood, Reviewed in One Sentence.

Writes a single-line product review of being an adult to /output/entry.txt.
Deterministic: the same sentence is written on every run.
Standard library only; no network, no randomness.
"""

import os

SENTENCE = (
    "One star: adulthood is paying bills to be tired, "
    "folding laundry at midnight, and calling it freedom."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
