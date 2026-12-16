"""The 3 A.M. Outage Status Page: one calm line.

Writes the single status line to /output/entry.txt, exactly as the
bounty gate expects: UTF-8 text, 1 to 140 characters, one sentence.
"""

from pathlib import Path

# Calm first (checkout down, payments safely queued), then the small
# escalation (1 engineer woke 3 more), then the deadpan final beat.
STATUS_LINE = (
    "3:07 a.m.: checkout is down, payments are safely queued, and "
    "1 engineer woke 3 more to negotiate with our database; "
    "it wants weekends."
)

MAX_CHARACTERS = 140
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate."""
    if not line.strip():
        raise ValueError("status line must not be blank")
    if "\n" in line:
        raise ValueError("status line must be a single line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"status line is {len(line)} characters, over {MAX_CHARACTERS}"
        )
    if not line.endswith("."):
        raise ValueError("status line must end as one complete sentence")
    return line


def main() -> None:
    line = validate(STATUS_LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
