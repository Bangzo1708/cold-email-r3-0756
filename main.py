"""Cold-email subject line formula entry.

Writes one reusable fill-in subject-line formula plus a filled example
that follows the formula word for word, to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

ENTRY = (
    "Formula: [Company]'s [step] drops [X%] of [users] "
    "— want the 2-minute fix?\n"
    "Example: Nimbus's checkout drops 18% of trial users "
    "— want the 2-minute fix?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
