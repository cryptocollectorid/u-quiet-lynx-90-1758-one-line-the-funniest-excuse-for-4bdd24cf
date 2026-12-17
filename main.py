"""Funniest excuse for being late to work."""
import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late - a goat climbed into my car and wouldn't leave "
    "until its owner arrived; he was late too, because of the goat."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
