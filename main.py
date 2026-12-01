import os
from pathlib import Path

# The Dinner Table Argument Line: one sharp sentence stating an unpopular
# food opinion that could start an argument at any dinner table.
# "Soup is not a meal" is the opinion; the second half is the punchline —
# a hot drink that got ambitious and brought a spoon.
ENTRY = "Soup is not a meal; it is a hot drink that got ambitious and brought a spoon."


def main():
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
