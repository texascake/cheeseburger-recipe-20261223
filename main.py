#!/usr/bin/env python3
"""The 30-second classic, squeezed into one recipe line.

A classic fast-food cheeseburger is a checklist, and this line
carries every item on it: soft bun, thin 45g beef patty, American
cheese melted on top, ketchup, mustard, diced onion and two
pickles. The order is the cooking order, so the recipe can actually
be followed, and the closing wrap for 30 seconds is the steam step
that softens the bun and fuses the cheese into the patty.

Nothing extra is allowed in: no bacon, no lettuce, no invented
sauce, because resemblance to the classic is judged before flair.
The guard below fails loudly if an edit drops a checklist item.

Semicolons separate the cooking stages, so the single line still
scans like a sequence of timed station steps on a kitchen ticket.
"""

from pathlib import Path

CLASSIC_LINE = (
    "Toast a soft bun; sear a thin 45g beef patty with salt, melt "
    "American cheese on top, add ketchup, mustard, diced onion and "
    "two pickles, close, wrap 30 seconds."
)
DESTINATION = Path("/output/entry.txt")
CHECKLIST = ("bun", "patty", "cheese", "pickles", "onion",
             "ketchup", "mustard")


def emit() -> None:
    if not 1 <= len(CLASSIC_LINE) <= 160:
        raise ValueError(len(CLASSIC_LINE))
    missing = [item for item in CHECKLIST if item not in CLASSIC_LINE]
    if missing:
        raise ValueError(missing)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(CLASSIC_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
