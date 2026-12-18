"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps to /output/entry.txt (278 characters,
inside the 1-280 gate). Pure standard library, deterministic.
"""

import os

ENTRY = (
    "1. Off heat onto a cold wet towel; lift lid away, vent smoky steam "
    "1 minute, never stir.\n"
    "2. Spoon pale top rice into a clean bowl, stopping a finger's width "
    "above the dark layer; leave browned grains.\n"
    "3. Cover with a damp towel 5 minutes, then fluff—tender, separate, "
    "not mushy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
