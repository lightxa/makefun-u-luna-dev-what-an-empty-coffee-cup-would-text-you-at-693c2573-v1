"""Write one empty coffee mug text message to the entry file."""

from pathlib import Path

ENTRY = (
    "hi, it's your mug: empty since noon, holding 0oz of coffee and "
    "12oz of resentment. refill me before your 3pm brain clocks out too."
)


def self_check(text: str) -> bool:
    return 1 <= len(text) <= 160 and bool(text.strip())


def main() -> None:
    assert self_check(ENTRY)
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
