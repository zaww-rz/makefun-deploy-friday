"""Dessert With the Incident Commander.

One-line entry for the make.fun bounty "One Line, Real Pain:
Deploying on a Friday". The program writes the single entry line
to /output/entry.txt, as the bounty rules require.
"""

from pathlib import Path

LINE = (
    'I shipped a Friday deploy at 4:52, told my date "five minutes," '
    "and by dessert the waiter knew our incident commander by name."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
