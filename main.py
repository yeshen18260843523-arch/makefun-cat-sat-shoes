"""A diplomatic dispatch from a household under feline occupation."""

import os

SHOE_STANDOFF = (
    "Sorry, boss — my cat has claimed my warm shoes, is staring me "
    "down, and moving her would violate our household peace treaty."
)


def dispatch_to_boss() -> str:
    if len(SHOE_STANDOFF) >= 160 or "cat" not in SHOE_STANDOFF:
        raise ValueError("treaty dispatch breached its terms")
    return SHOE_STANDOFF


def main() -> None:
    note = dispatch_to_boss()
    print(note)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as note_file:
            note_file.write(note + "\n")


if __name__ == "__main__":
    main()
