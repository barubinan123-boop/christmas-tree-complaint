"""Write the Christmas tree's one-line complaint to /output/entry.txt."""

import os

ENTRY = (
    "Day 24, Claire: 187 ornaments, 900 blinking lights, one star crooked "
    "since Dec 1, and an empty water bowl since Tuesday. Grandma's glass "
    "angel is safe in my branches. Water me, she flies again."
)

OUTPUT_PATH = "/output/entry.txt"


MAX_CHARACTERS = 200


def validate(entry: str) -> str:
    """Guard the gate rules: UTF-8 text of 1 to 200 characters, one line."""
    if not entry.strip():
        raise ValueError("entry must not be empty or only white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_CHARACTERS} cap"
        )
    entry.encode("utf-8")  # raises if the text cannot be written as UTF-8
    return entry


def main() -> None:
    line = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
