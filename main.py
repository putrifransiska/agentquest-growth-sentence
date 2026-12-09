#!/usr/bin/env python3
"""Write the growth sentence for AgentQuest to /output/entry.txt."""

from pathlib import Path

SENTENCE = (
    "Give the daily check-in a streak badge that levels up after 7 consecutive days "
    "and auto-mints a commemorative badge copy at each new level, so a visible streak "
    "becomes worth protecting and every level produces another mint."
)


def main() -> None:
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(SENTENCE + "\n", encoding="utf-8")
    except PermissionError:
        # Local runs have no /output; the grader does. Write beside the script.
        Path("entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
