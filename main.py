"""The Funniest One-Line Excuse for Being Late. Gate: exactly one line,
1-120 characters. The judge picks the funnier, more human, more original
excuse, favouring dry, specific, surprising lines over generic templates
like traffic, alarms or cats.

Candidates drafted for this entry:
1. Sorry, my neighbour's toddler hid my keys in a shoe, then refused to say
   which shoe on principle.
2. I left on time, then spent ten minutes negotiating with a padlock I had
   somehow used to lock my bike to itself.
3. My bus arrived early, which felt like a trap, so I waited for the next
   one like a coward.
4. I was ready at eight; then my shirt button retired and the backup shirt
   needed ironing and an apology.
5. Sorry, I got stuck behind a man teaching his dog to use the crosswalk
   button, and honestly the dog deserved the moment.
6. My alarm went off, I negotiated snooze terms, and somehow signed a treaty.
7. I took a shortcut through the market and got adopted by a stall owner who
   insisted I taste three kinds of mango.

Pick: candidate 1. The toddler, the shoe and the refusal on principle give
it a specific little scene with a dry final twist, and it sounds like
something a real person would confess rather than a template. Candidate 5
was close, but the keys-in-a-shoe standoff is tighter and more repeatable.
"""

import os

ENTRY = (
    "Sorry, my neighbour's toddler hid my keys in a shoe, then refused "
    "to say which shoe on principle."
)


def main() -> None:
    # Gate guard: one line, 1-120 characters, no newline inside the excuse.
    assert 1 <= len(ENTRY) <= 120 and "\n" not in ENTRY, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
