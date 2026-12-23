"""make.fun one-line entry: Santa's backup reindeer naming.

The joke names the backup reindeer after the undo shortcut:
when the sleigh run goes wrong, he rewinds the last mistake
and everyone pretends the chimney incident never happened.
"""

import os

# The entry is assembled from fragments so each beat of the
# joke stays readable and easy to tweak on its own.
NAME = "Name him Ctrl-Z"
SETUP = "when Christmas goes wrong"
ACTION = "he undoes the last mistake"
PUNCHLINE = "pretends the sleigh never hit that chimney"


def build_entry() -> str:
    """Join the fragments into the final one-line entry."""
    first_half = f"{NAME}: {SETUP}, {ACTION}"
    second_half = f"and {PUNCHLINE}."
    return f"{first_half} {second_half}"


def write_entry(entry: str) -> str:
    """Write the entry to the grader output path."""
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry)
    return path


def main() -> None:
    entry = build_entry()
    assert len(entry) <= 160, f"entry too long: {len(entry)} chars"
    path = write_entry(entry)
    print(entry)
    print(f"({len(entry)} chars -> {path})")


if __name__ == "__main__":
    main()
