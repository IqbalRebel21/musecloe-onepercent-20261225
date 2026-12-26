"""One Percent, One Last Line -- a dying phone's final one-liner.

Autopsy of the two submitted rounds (paid 10, final 2026-12-26T09:00Z):
- Round 1 ranked 204/1300 (~59th percentile) with an ex-texting cliffhanger
  ending on "grave": relatable, but the notification premise is contrived,
  "taking the rest" is vague, and "grave" is a cliche punch word.
- Round 2's rewrite fell to 668/1574, score 444619 (~44th percentile) with
  a funeral/progress-bar metaphor: abstract, no concrete 1% moment, no
  embarrassing owner habit exposed, and a punch ("progress bar") that is
  a concept rather than a personal reveal. Proven weak; discarded whole.

Tournament (>=8 new angles, pairwise vs BOTH old lines and each other;
judged on laugh, dying-phone voice, economy, plus second-turn reveal and
personal final-word punch):
- A "almost there" text to Mom sent from bed: universal lie, phone as the
  only witness who knows the sender never left bed; final word "bed"
  flips the quote. Beat round 1 on every criterion.
- B 2 a.m. search history ("rehearse arguments in the shower"): very
  specific laugh, but longest (111 chars) and reuses round 1's
  taking-secrets-to-the-grave structure. Lost to A on economy/freshness.
- C snoozed 6:30 alarm called "discipline": funny label, common premise.
- D Do Not Disturb vs checking who's online for "closure": clever feature
  voice, but overlaps round 1's ex angle and the contrast is forced.
- E Face ID squinting / practicing smiles for the front camera: strong
  phone-only voice, mild laugh, weak final word.
- F dying autocorrect finally saying "duck you": big laugh, but
  profanity-adjacent for a clean-humor brief and reads as a typo to some.
- G tell my charger I loved it / "five more minutes": sentimental,
  vague second turn, soft punch.
- H unsent Notes-app apology: phone-only knowledge, sadder than funny.
- I dimming vs max brightness at 3 a.m. called "self-care": economical,
  thin personal punch.
- J deleting 300 screenshots for one more screenshot: neat loop, almost
  no dying-phone voice.
Every candidate beat round 2; only A and B clearly beat round 1, and A
beat B on economy (75 vs 111 chars), explicit fading voice, and a
single-word final flip. A was then tightened from a "screen's fading,
one honest last line" draft to "fading honestly", which keeps the
dimming/dying voice and adds the honesty contrast that sets up the lie.

Why the winner clearly beats round 1: concrete witnessed moment instead
of a contrived notification, a specific embarrassing habit (lying to Mom
about being en route) exposed in the second turn, the personal punch
lands on the very last word ("bed") instead of the cliche "grave", and
it does all of that in 75 characters versus round 1's 102.
"""

import os

LINE = "At 1%, I'm fading honestly—unlike you, texting Mom 'almost there' from bed."


def main() -> None:
    assert 1 <= len(LINE) <= 159, f"line must be 1-159 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.startswith("At 1%,"), "line must open at 1% battery"
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
