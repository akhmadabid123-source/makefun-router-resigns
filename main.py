"""One-line entry: I Resign at Nine."""

import os

ENTRY = (
    "I don't die at 9 p.m., I resign: five people streaming, one updating a game, and you still call it 'the Wi-Fi being weird.'"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY, "entry must stay one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
