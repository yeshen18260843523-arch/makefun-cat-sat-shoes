"""A one-line alibi involving bribery, a nap, and emergency footwear."""

from pathlib import Path

SHOE_HOSTAGE_ALIBI = (
    "Sorry I'm late — my cat sat on my shoes, refused every bribe, "
    "then fell asleep, so I had to choose between waking her and "
    "wearing two oven mitts to work."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_EXCLUSIVE_LENGTH = 160


def validate(candidate: str) -> None:
    """Check the format and the essential beats of this particular excuse."""
    if len(candidate) >= MAX_EXCLUSIVE_LENGTH:
        raise ValueError(f"entry must be under 160 characters, got {len(candidate)}")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("entry must stay on a single line")
    if "cat sat on my shoes" not in candidate:
        raise ValueError("the cat must be seated on the shoes")
    if "oven mitts" not in candidate:
        raise ValueError("the emergency footwear punchline is missing")
    if "fell asleep" not in candidate:
        raise ValueError("the nap that traps the narrator is missing")
    if "refused every bribe" not in candidate:
        raise ValueError("the failed bribery attempt must precede the nap")


def main() -> None:
    validate(SHOE_HOSTAGE_ALIBI)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SHOE_HOSTAGE_ALIBI, encoding="utf-8")
    print(SHOE_HOSTAGE_ALIBI)


if __name__ == "__main__":
    main()
