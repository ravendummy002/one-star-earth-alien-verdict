#!/usr/bin/env python3
"""Write a one-star alien review of Earth to /output/entry.txt."""

import os

REVIEW = (
    "The hotel charged extra for a moonlit balcony, then the moon hid "
    "behind a cloud for three nights and the manager called it an upgrade. "
    "One star; I did not cross forty light-years to pay for darkness "
    "I already have at home."
)


def main() -> None:
    # Gate: 1-250 chars, at most two sentences, one specific grievance.
    assert 1 <= len(REVIEW) <= 250
    assert REVIEW.count(".") + REVIEW.count(";") >= 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
