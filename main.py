"""Text From Dad entry: write one dad-text reply to entry.txt."""

import os
import sys
from pathlib import Path

DAD_TEXT = (
    "Your mother thinks you're dead. I told her you're just ignoring us. "
    "Somehow that made it worse. Call her. "
    "And bring back my good screwdriver. - Dad"
)


def output_dir() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_text(text: str) -> str:
    if not text.strip():
        raise ValueError("dad text is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("dad text must stay on one line")
    if len(text) > 160:
        raise ValueError(f"dad text is {len(text)} characters, over the 160 limit")
    return text


def main() -> None:
    text = check_text(DAD_TEXT)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    path = target / "entry.txt"
    path.write_text(text, encoding="utf-8")
    written = path.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("entry.txt read-back does not match the dad text")


if __name__ == "__main__":
    main()
