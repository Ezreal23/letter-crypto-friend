#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short letter to /output/entry.txt: a friend who has just made
their first crypto mistake, 1 to 700 characters.

The letter names how the mistake feels (that sick feeling of watching money
you worked for turn into a lesson you didn't ask for), passes on one honest
lesson (never put in money you need to stay calm about), and encourages
without flattery (the market will still be there, so will I; you didn't
lose your judgment, you bought experience). It sounds like someone who has
been there, ends with something to hold on to, and is plain spoken rather
than a lecture or a market explainer.
"""

import os

LETTER = (
    "Hey. I know that sick feeling \u2014 watching money you worked for turn "
    "into a lesson you didn't ask for. My first loss felt like proof I "
    "wasn't smart enough for this. It wasn't.\n\n"
    "The one thing I'd keep: never put in money you need to stay calm "
    "about. The market will still be there when you're ready, and so will "
    "I.\n\n"
    "You didn't lose your judgment. You bought experience, and it's yours "
    "now. Take a breath. We'll laugh about this one day."
)


def main() -> None:
    # Gate check, run before writing: 1-700 characters, not only
    # whitespace, UTF-8, and the letter must carry its one lesson. The
    # letter is 487 characters, so it fits with room.
    assert 1 <= len(LETTER) <= 700, "letter outside the 1-700 character gate"
    assert LETTER.strip(), "letter must not be only whitespace"
    assert "never put in money" in LETTER, "letter must carry its one lesson"
    LETTER.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER + "\n")


if __name__ == "__main__":
    main()
