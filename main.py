#!/usr/bin/env python3
"""The Honest Excuse: print one honest excuse for missing a deadline."""

LINE = (
    "Honestly, I missed the deadline because I spent hours polishing "
    "the easy parts to avoid admitting I was stuck on the hard part "
    "— and by the time I admitted it, mostly to myself, it was already due."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "line must fit the 1-280 character gate"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass  # local run without /output; stdout still carries the line
    print(LINE)


if __name__ == "__main__":
    main()
