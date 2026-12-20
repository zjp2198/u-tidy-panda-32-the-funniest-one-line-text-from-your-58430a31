#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Alarm Clock After the
Fifth Snooze entry.

Writes one line: the text an alarm clock sends after the
fifth snooze. It was set last night for a morning person
who does not exist, so it is no longer an alarm -- it is a
witness. Deterministic, standard library only.
"""
import os
import sys

# Revised from the first draft ("You set me last night for a
# disciplined person who does not exist. This is snooze five.
# I am documenting the fraud."): "morning person" is the exact
# lie told the night before, so it replaces "disciplined
# person"; "snooze five" stays as a timestamp so the fifth
# hit is in the text, not just the premise; and documenting
# fraud is paperwork, where a witness is a verdict -- the
# clock's job has changed from waking you to testifying
# about you. The em dash holds that last beat for one breath.
LINE = (
    "You set me last night for a morning person who does not "
    "exist. Snooze five: I'm no longer your alarm — I'm a witness."
)


def main() -> None:
    # Gate self-check: one line, under 140 characters, not blank.
    assert 1 <= len(LINE) < 140 and LINE.strip() and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
