"""Self-incriminating bug-report subject line.

Craft notes: a bug subject line should sound like a ticket, so it opens
with [BUG] and complains about a feature ("Undo won't restore..."). The
self-incrimination has to sneak in as the reporter's own confession:
they deleted the production database, and the motive is the punchline —
curiosity about whether the warning dialog was bluffing. Every reader
has clicked through a warning; the joke is that this reporter treated
the scariest one in software as a dare. No jargon beyond "production
database", so a general audience gets it in one breath.
"""

import os
import stat

LINE = (
    "[BUG] Undo won't restore the production database I deleted to see "
    "if the warning was serious"
)
MAX_CHARS = 200


def main() -> None:
    # Gate: 1..200 characters of UTF-8, one line, not only whitespace.
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # The grader reads outputs as another user: keep the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
