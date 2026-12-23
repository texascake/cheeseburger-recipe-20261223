#!/usr/bin/env python3
"""Write the entry line for the make.fun cheeseburger competition.

The program writes exactly one line of text to /output/entry.txt: a
one-line recipe for a classic fast-food cheeseburger. The output path
is absolute because the grader may run this program from any working
directory. The asserts guard the competition gate, which allows only
1-160 characters on a single line, and keep the classic checklist in
the line -- soft bun, thin beef patty, American cheese, pickles,
diced onion, ketchup and mustard -- since the judge weighs the
resemblance to the classic above vivid wording.
The concrete measures -- a 45g patty, two pickles, a 30-second wrap
-- make the single line reproducible as an actual recipe rather than
a mere ingredient list, without adding any non-classic extras.
"""

import os

RECIPE = (
    "Toast a soft bun; sear a thin 45g beef patty with salt, melt "
    "American cheese on top, add ketchup, mustard, diced onion and "
    "two pickles, close, wrap 30 seconds."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(RECIPE) <= 160, len(RECIPE)
    assert "\n" not in RECIPE
    for part in ("bun", "patty", "cheese", "pickles", "onion",
                 "ketchup", "mustard"):
        assert part in RECIPE, part
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
