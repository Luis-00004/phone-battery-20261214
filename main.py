#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You — make.fun entry.

The rideshare-rating reversal: at 3%, the battery stops being the
thing being judged and files the review itself. The owner becomes
the problem passenger — one star — while the evidence is a single
specific, ordinary-week detail: he charged the phone in a hot car,
called it self-care, and still rated himself five stars. The joke
lands on the gap between the battery's one star and his five.
"""

import os
import sys

# The line is composed from named beats, in reading order.
STATUS = "I'm at 3%."
REVERSAL = "Passenger review: one star —"
EVIDENCE = "charged in a hot car, called it self-care,"
PUNCHLINE = "rated himself five stars."

BEATS = (STATUS, REVERSAL, EVIDENCE, PUNCHLINE)
LINE = " ".join(BEATS)

DEFAULT_OUTPUT = "/output/entry.txt"


def check_line(line):
    """Guard the kit limits before anything is written.

    The entry must stay a single line of at most 25 words and
    1-200 characters; fail loudly instead of writing a bad entry.
    """
    word_count = len(line.split())
    if word_count > 25:
        raise SystemExit(
            f"Entry line is {word_count} words; limit is 25 words."
        )
    if not 1 <= len(line) <= 200:
        raise SystemExit(
            f"Entry line is {len(line)} characters; limit is 1-200 characters."
        )


def main(argv):
    if len(argv) > 2:
        print(f"Usage: {argv[0]} [output_path]", file=sys.stderr)
        return 2

    check_line(LINE)
    output_path = argv[1] if len(argv) == 2 else DEFAULT_OUTPUT
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
