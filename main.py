"""The 3-Minute Barista Cold Brew Concentrate Formula.

Three candidates were drafted (each <=180 chars, each with exact coffee
and water grams, a grind cue, a steep time, a dilution ratio, and one
anti-bitterness secret), then compared pairwise on the judge's criteria:
ratio precision, repeatability, flavor balance, crystal-clear steps.

A (174 chars): "100g coarse coffee + 800g room-temp water (1:8). Stir,
   cover, steep 16h, paper-strain. Dilute 1:2 (concentrate:water) over
   ice. Secret: never squeeze grounds, or it's bitter."
B (170 chars): "80g coarse coffee + 640g cold water. Cover, steep 14h at
   room temp, paper-filter. Serve 1:2 with water over ice. Secret:
   coarse grind, no squeezing = sweet, never bitter."
C (157 chars): "60g extra-coarse coffee + 480g filtered water. Cover,
   steep 12h, strain, don't press. Dilute 1:1.5 over ice. Secret: cold
   water only; heat pulls bitter oils."

A vs B: both are 1:8, but A states the ratio outright and labels the
dilution direction "(concentrate:water)", so a new barista cannot flip
it; B's "Serve 1:2 with water" is ambiguous and its secret wastes words
repeating the grind. A's 16h steep extracts fuller, sweeter balance
than B's 14h. A wins on precision and clarity.
A vs C: C is shortest, but extra-coarse at only 12h risks a thin, sour
cup, its 1:1.5 dilution lands stronger, and its secret (avoid heat) is
moot in a cold brew. A is the most repeatable and balanced. A wins.
B vs C: B beats C on temperature cue and balance, but still loses to A
on labeled ratios. Winner: A -- every number a new barista needs is on
the card, in order, with nothing left to guess.
"""

import os

ENTRY = (
    "100g coarse coffee + 800g room-temp water (1:8). Stir, cover, "
    "steep 16h, paper-strain. Dilute 1:2 (concentrate:water) over ice. "
    "Secret: never squeeze grounds, or it's bitter."
)

assert 1 <= len(ENTRY) <= 180
assert "\n" not in ENTRY


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
