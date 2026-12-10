#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest entry.

Entry line (114 chars, within the 1-140 gate):
    "My phone died at 1% right as I typed 'I'm fine, my phone is about
    to--' and now my mom has called the police twice."

Why this line, mapped to the judge brief (criteria in order):
1. On-topic: the whole joke is the phone dying at 1% battery, mid-text.
2. Instantly recognisable moment: the hurried goodbye text ("I'm fine,
   my phone is about to--") is cut off mid-sentence by the death at 1% --
   the exact panic the brief names.
3. Unexpected turn: the reassurance itself is the trap -- the phone dies
   while the speaker is typing that they are fine, and the reveal is the
   escalation nobody saw coming: mom has called the police twice.
4. Warm and self-recognising: the speaker is the butt of the joke, not a
   mocked third person; mom's overreaction reads as love, not ridicule.
5. Tight wording: one breath, no padding before the punchline; the quoted
   text IS the setup and the police line IS the payoff.

Alternatives considered and rejected (pairwise, by the same brief):
- Bomb-defusal simile ("typing one letter per second like defusing a
  bomb"): recognisable, but the simile is a common comparison -- the
  reveal is predictable, so it loses on criterion 3.
- Defibrillator simile ("held my phone to the charger like a doctor
  shouting 'Clear!'"): tight and visual, but a simile, not a narrative
  twist; the police escalation is a bigger, more human laugh.
- "Left me on read" relationship joke: clever, but the dying-at-1%
  moment itself is weaker, so it loses on criterion 2.
"""

import os

LINE = (
    "My phone died at 1% right as I typed 'I'm fine, my phone is about "
    "to\u2014' and now my mom has called the police twice."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
