"""Hot Take — one line on AI coding agents.

Writes exactly one line to the output directory's entry.txt: a single
unhedged sentence arguing that AI coding agents did not replace junior
developers — they exposed how much of senior code review was never
rigorous in the first place.

Before writing, the line is validated against this competition's gate:
exactly one line, 1-199 characters, not only whitespace. A line that
fails any of these checks raises ValueError instead of being written.
"""

import os

LINE = (
    "AI coding agents didn't replace junior devs \u2014 they proved "
    "most senior code review was just vibes, formatting nits, and "
    "'looks good to me.'"
)

MAX_CHARS = 199


def validate_line(line: str) -> None:
    """Reject any line that would fail the one-line entry gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Round-trip check: what landed on disk must pass the same gate.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    validate_line(written)
    if written != LINE:
        raise ValueError("written entry does not match the source line")


if __name__ == "__main__":
    main()
