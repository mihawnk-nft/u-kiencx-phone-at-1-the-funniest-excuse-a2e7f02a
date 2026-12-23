#!/usr/bin/env python3
"""Phone at 1%: The Funniest Excuse — make.fun entry.

Writes one funny line (<=140 characters), in the dying phone's own voice,
to /output/entry.txt. Pure standard library, no network, deterministic.

The line is built as an escalation the judge brief rewards: a clear excuse
for dying at 1% (ignored warnings, filming through the battery, a charger
found too late), told by the phone itself, with the punch landing last —
the owner is named the villain in the phone's will.
"""

import os

LINE = (
    "I'm dying at 1% because you ignored 20%, filmed through 10%, "
    "and only now found a charger \u2014 you're the villain in my will."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
