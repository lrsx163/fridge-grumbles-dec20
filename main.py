"""What the Fridge Grumbles at 2 AM.

Writes one refrigerator complaint (at most 139 characters) to
/output/entry.txt.
"""

import os

ENTRY = (
    "Oh, 2 AM, barefoot again, asking who ate the cake \u2014 sweetheart, "
    "I keep the empty plate at 37 degrees, and it has your fingerprints."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
