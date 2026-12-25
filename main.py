"""One Percent, One Last Line.

Writes one dramatic, funny final line from a smartphone clinging to
1 percent battery to /output/entry.txt for the make.fun harness.
When /output does not exist (local runs), writes entry.txt in the
current directory instead so the exact text can be inspected.
"""

from pathlib import Path

# The phone's last words, picked by pairwise comparison of ten
# drafts against the judge's criteria in order: on the 1-percent
# moment first, then the laugh, the dying phone's voice, a punch
# at the very end, and instant readability.
#
# Why this one won its semifinals:
# - Against "You ignored me at 20%, mocked me at 10%, and now at
#   1% you suddenly believe in miracles." -- a clean rule of three,
#   but a familiar trope with a wry laugh and nothing at stake.
#   The winner adds an irreversible cost: information withheld
#   forever, which lands the bigger, quicker laugh.
# - Against "...Honestly, I feel invinci-" -- the cut-off gag has
#   comic timing, but half the field will die mid-word; the
#   winner's turn is in the situation, not just the punctuation.
# - Against the self-aware "I died during this sentence" draft --
#   clever, but meta, with the thinnest dying-phone voice.
#
# The polish pass cut "With 1% left, my final notification is"
# down to "At 1%, my last notification is": the moment is named
# in the first three characters, "last" doubles the finality of
# the closing word, and the funniest word, "grave", stays last
# with nothing after it to dilute the punch.
LINE = (
    "At 1%, my last notification is your ex texting "
    "'we need to talk'\u2014and I'm taking the rest to my grave."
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
