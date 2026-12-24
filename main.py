"""Empty Mug, 3 PM: The Refill Text.

Writes one witty text message from an empty desk mug begging
its owner for an afternoon refill to /output/entry.txt.
"""

import os

ENTRY = (
    "3pm. Still empty. The water bottle got two refills, the plant got "
    "watered. Refill me before I become a souvenir."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
