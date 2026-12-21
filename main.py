"""Santa's late delivery excuse: one line, written to /output/entry.txt."""

import os

ENTRY = (
    "Sorry I'm late — the elves gift-wrapped the sleigh again, "
    "and the only scissors were inside it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
