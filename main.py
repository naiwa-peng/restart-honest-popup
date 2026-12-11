#!/usr/bin/env python3
"""Writes the honest restart popup line to /output/entry.txt."""

LINE = (
    "Restart required. I see you're mid-lesson with 40 students watching "
    "the projector. Perfect timing. Your unsaved slides? Never heard of them."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "entry line must be 1-199 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
