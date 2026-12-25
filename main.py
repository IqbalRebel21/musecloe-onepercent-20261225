"""One Percent, One Last Line.

Writes one dramatic, funny final line from a smartphone clinging to
1 percent battery to /output/entry.txt for the make.fun harness.
When /output does not exist (local runs), writes entry.txt in the
current directory instead so the exact text can be inspected.

Round 2 rewrite. The round 1 line -- "At 1%, my last notification
is your ex texting 'we need to talk'--and I'm taking the rest to
my grave." -- placed 204 of 1300 at about a 59 percent win rate:
good, not elite. Its specific flaws, judged pairwise:

- Two stacked cliches: the ex texting "we need to talk" and
  "taking it to my grave" are among the most repeated tropes in
  this field, so a pairwise judge has seen near-twins many times.
- A thin dying-phone voice: it is a notification joke, not a
  desperate phone spending its last moments; swap the phone for
  a letter and the joke barely changes.
- A predictable punch: once "taking the rest" lands, "grave" is
  already guessed, so the long setup pays off with no turn.

The replacement was picked by a pairwise tournament of six fresh
candidates against the judge's criteria in order (on the
1-percent moment, the laugh, the dying phone's voice, a punch at
the very end, instant readability):

- "At 1%, remember: I survived drops, rain, and your toddler--
  only to die for 'just one more video.'" Relatable, but the
  drops-and-toddler list is generic and the closing phrase is
  stock; the winner's image is one only a phone can have.
- "I'm at 1% and you're opening TikTok. At my funeral, please
  act surprised." Short and sharp, but its funeral is a plain
  trope; the winner's funeral comes with a progress bar.
- "At 1%, mute the group chat--I refuse to die to 47 more
  notifications that just say 'k'." Very relatable and the final
  'k' is a clean punch, but its voice is only a command; the
  winner opens with an explicit last request, and voice ranks
  above sharpness in the brief.
"""

from pathlib import Path

# - "At 1%, battery saver is on, my screen is dim, and somehow
#   my expectations of you are even lower." A neat turn, but
#   "lowered expectations" is a familiar phrase; the winner's
#   laugh is bigger because the image is new.
# - "Tell the charger I waited, tell your alarm I tried, and
#   tell yourself 1% was never a plan." The strongest dramatic
#   voice of the losers, but a wry, small laugh -- and the brief
#   weighs the laugh before the voice.
#
# Against the round 1 line the winner is clearly ahead on every
# criterion that differs: one fresh, phone-specific turn instead
# of two cliches, an explicit last request instead of a
# notification report, and a punch ("progress bar") that cannot
# be guessed from the setup and sits as the final words.
#
# Variant polish: dropping "my last request" was shorter but
# lost the final-words voice, which the brief ranks above
# economy; "my dying wish is simple" added length with no extra
# laugh. "No update, no restart" keeps a staccato, pleading
# rhythm, and the parallel "not a reboot / a funeral" turn
# lands the whole joke in the last five words. 104 characters,
# inside the 1-159 gate, clean and readable at once.
LINE = (
    "At 1%, my last request: no update, no restart. "
    "That's not a reboot\u2014that's a funeral with a progress bar."
)


def output_path() -> Path:
    """Return the harness output path, or a local fallback."""
    harness_dir = Path("/output")
    if harness_dir.is_dir():
        return harness_dir / "entry.txt"
    return Path("entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 159, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only white space"
    output_path().write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
