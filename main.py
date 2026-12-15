"""Entry for make.fun: What Your Phone Battery Really Thinks of You Wins."""

import os

ENTRY = (
    "Three percent left, and you chose flashlight, 4K video, and doomscrolling. "
    "I warned you at twenty. I begged at ten. Tell charger I loved her."
)


def validate(entry: str) -> str:
    assert 1 <= len(entry) <= 200
    assert len(entry.split()) <= 25
    return entry


def main() -> None:
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
