"""Write one excuse for missing a meeting to /output/entry.txt."""

import os

LINE = (
    "Sorry, I rehearsed my update in the shower, the shampoo applauded, "
    "and my brain filed the meeting as attended."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
