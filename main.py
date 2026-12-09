#!/usr/bin/env python3
"""Friday 5 PM Hotfix — the entry program.

The commit message lives in one-liner.txt: one line of at most 100
characters, the subject line of a Friday 5 PM production hotfix. It
says what broke and that it is fixed, in the fewest hard words, so the
engineer reading the log at 17:40 can go home.

This program checks the line fits and prints it the way it will read
in the history: plainly, with no exclamation marks doing any work.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 100  # the bounty's limit


def load_message(path: Path = LINE_FILE) -> str:
    """Return the single commit line, refusing a postmortem."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"found {len(lines)} lines; the postmortem is a different document")
    if len(lines[0]) > MAX_CHARS:
        raise SystemExit(f"{len(lines[0])} characters: it is 5 PM, nobody reads further")
    if not lines[0].startswith("fix:"):
        raise SystemExit("not a fix commit: the log must know the fire is out")
    if "!" in lines[0]:
        raise SystemExit("exclamation marks do not patch production")
    return lines[0]


def deliver(text: str) -> str:
    """Write the entry to /output/entry.txt, where the grader reads it.

    The bounty's gate checks that file, not stdout, so the line is
    written there first and printed second.
    """
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass
    return text

def main() -> None:
    print(deliver(load_message()))


if __name__ == "__main__":
    main()
