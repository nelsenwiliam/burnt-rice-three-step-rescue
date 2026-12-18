"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps to /output/entry.txt, inside the
1-280 character gate. Pure standard library, deterministic.
"""

import os

MAX_CHARS = 280

# One tuple item per rescue step, in the order a cook follows them:
# stop the scorch and vent the smoke, lift only the clean top layer,
# then rest it under a damp towel so it fluffs up separate, not mushy.
STEPS = (
    "1. Pot off heat onto a cold wet towel; lift lid away, vent smoke "
    "1 minute, never stir.",
    "2. Spoon only pale top rice to a clean bowl, stopping a finger "
    "above dark layer; skip browned grains.",
    "3. Cover bowl with damp towel 5 minutes, then fluff gently—tender, "
    "separate, not mushy.",
)


def build_entry() -> str:
    """Join the steps and refuse to emit anything outside the gate."""
    if len(STEPS) != 3:
        raise ValueError(f"expected exactly 3 steps, got {len(STEPS)}")
    entry = "\n".join(STEPS)
    if not entry.strip() or not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}"
        )
    return entry


def main() -> None:
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
