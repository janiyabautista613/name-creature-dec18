# SPDX-License-Identifier: MIT
"""Name This Creature — make.fun entry.

Writes one invented creature name plus a single-line description to
/output/entry.txt, exactly as this competition's rules require: a
program in a new repository (main.py) writes one text there, and a
sealed scorer checks it is UTF-8 text of 1 to 280 characters before
the judge compares entries pairwise on wit and originality.

Angle notes: the judge brief rewards a fresh coinage (not a stock
monster word or a lazy compound), a joke or telling detail rather
than a plain fact, and a name and description that make each other
sharper. So the name is coined from "credulous" — the creature's
defining trait is that it believes people — and the description
turns that trait into a body: every lie it swallows grows it a new
eye. The twist is that the adaptation works too well. A creature
that can see through everyone ends up mostly eyes, and the social
cost lands in the last clause: the elders have stopped going to
parties. One reading pictures the shy little lizard, the accumulating
eyes, and why it stays home.
"""

from pathlib import Path

# Tightening pass: "each time" and "elders" cut the filler, and the
# semicolon separates setup from payoff so the last clause — the
# social cost of seeing through everyone — lands as the punchline.
LINE = (
    "The Credulisk: a shy little lizard that grows a fresh eye each "
    "time someone lies to it; the elders are mostly eyes, and have "
    "stopped going to parties."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line must be 1-280 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
