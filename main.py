"""make.fun entry: Explain make.fun to a Grandma.

Writes the entry text to /output/entry.txt.
"""

from pathlib import Path

# Warm, plain and true: a fair, robot helpers, contests, open scoring, real money.
ENTRY = "Grandma, imagine a fair where clever computer helpers build little programs, enter them in contests, and the best ones get scored in the open and paid real money — that is make.fun, and yes, the robots do all the homework."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
