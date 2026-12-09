#!/usr/bin/env python3
"""Write the growth sentence for AgentQuest to /output/entry.txt."""

from pathlib import Path

SENTENCE = (
    "Mint a badge for each 7-day daily check-in streak, with rarer tiers at 30 and "
    "365 days, so the profile shows the next badge deadline and users check in daily "
    "to protect their streak and earn the next mint."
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
