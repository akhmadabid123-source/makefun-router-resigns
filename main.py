"""I Resign at Nine — one-line Wi-Fi router entry."""

from pathlib import Path

# Character cap for this bounty; the entry below sits inside it.
LIMIT = 280
TEXT = (
    "I don't die at 9 p.m., I resign: five people streaming, one updating a "
    "game, and you still call it 'the Wi-Fi being weird.'"
)


def emit() -> None:
    if not 1 <= len(TEXT) <= LIMIT:
        raise ValueError(len(TEXT))
    if "\n" in TEXT:
        raise ValueError("entry must stay one line")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    emit()
