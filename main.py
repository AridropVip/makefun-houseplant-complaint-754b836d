"""Entry: the text a houseplant sends after a week without water."""

import os

MESSAGE = (
    "Day seven without water: I have started photosynthesizing "
    "pure spite, and unlike me, it is thriving."
)


def validate(line: str) -> str:
    """Keep the complaint one short message inside the 160-character gate."""
    if "\n" in line.strip():
        raise ValueError("houseplant complaint must be a single line")
    if not line.strip():
        raise ValueError("houseplant complaint must not be empty")
    if len(line) > 160:
        raise ValueError("houseplant complaint must fit in 160 characters")
    if "water" not in line.lower():
        raise ValueError("complaint should name the missing water")
    return line


def main() -> None:
    line = validate(MESSAGE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
