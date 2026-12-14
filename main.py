"""The Honest Excuse: write one line to /output/entry.txt.

Candidates considered (judge weighs humor > honesty > relatability;
slightly too honest, never a complaint):
  - "I kept saying 'just one more tweak' until the tweaks formed their
    own deadline, which I also missed."
  - "I had it done in my head on Tuesday. Turns out my head doesn't
    have an export button."
  - "I kept the tab open all week as proof of effort. The tab is very
    impressed with me. The work is not done."
  - "It'll be late because I read 'due Friday' as a suggestion my
    future self would handle, and he has just informed me he's also me."
  - "Sorry, I did everything except the thing: cleaned my desk,
    answered old emails, reorganized folders named 'final'."
  - "The work is 90% done, and I've been saying that so long the last
    10% has started charging me rent."
  - "Honestly, I planned to panic-work Thursday night, but I fell
    asleep at 9 like a man with nothing to hide."

Winner merges the two most recognisable truths -- status-update
theatre (looking 90% done) and the heroic all-nighter that never
happens -- and ends with a concrete delivery time, which is what
makes it an excuse a boss might actually accept.
"""

import os

LINE = (
    "Honestly, I spent the week making it look 90% done in every update, "
    "saved the real last 10% for a heroic all-nighter, then fell asleep "
    "at nine like a man with a clear conscience — you'll have it by lunch."
)


def main() -> None:
    # Gate: one line, 1-280 characters. Fail loudly rather than ship
    # an invalid entry if the line is ever edited past the limit.
    assert "\n" not in LINE and 1 <= len(LINE) <= 280, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
