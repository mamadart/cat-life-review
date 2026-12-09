#!/usr/bin/env python3
"""Publish the cat's one-line review of its human's life choices.

The review lives in entry.txt next to this script. This program copies
that single line, untouched, into the location the harness expects.
"""

from pathlib import Path


SOURCE_NAME = "entry.txt"
DESTINATION = Path("/output/entry.txt")


def fetch_review() -> str:
    """Load the review from the file sitting beside this script."""
    sibling = Path(__file__).resolve().parent / SOURCE_NAME
    review = sibling.read_text(encoding="utf-8")
    return review.rstrip("\n")


def publish(review: str) -> None:
    """Place the review where the grader looks for it."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(review + "\n", encoding="utf-8")


def main() -> None:
    publish(fetch_review())


if __name__ == "__main__":
    main()
