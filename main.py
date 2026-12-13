"""Print a one-line excuse and save it where the bounty expects it.

The joke is tiny, but the plumbing is deliberately polite and explicit:
resolve the output location, make sure its folder exists, write the
entry with a trailing newline, then report a couple of simple counts
so a human can sanity-check the result at a glance.
"""

import os
from pathlib import Path


ENTRY = "Your agent gave Hello World a 400-line config: one line to say hello, 399 to ask after its mother, its health, and whether it has eaten."


def resolve_output_path() -> Path:
    """Return the file the entry should be written to.

    MAKEFUN_OUTPUT_DIR normally names a directory, in which case the
    entry lands in entry.txt inside it. If the value already ends in
    .txt, it is treated as the file path itself.
    """
    raw_value = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    candidate = Path(raw_value)
    if candidate.suffix == ".txt":
        return candidate
    return candidate / "entry.txt"


def write_entry(entry: str, destination: Path) -> None:
    """Create the parent folder if needed, then write the entry."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry + "\n", encoding="utf-8")


def describe(entry: str) -> str:
    """Build the short summary printed after the entry itself."""
    characters = len(entry)
    words = len(entry.split())
    return f"({characters} characters, {words} words)"


def main() -> None:
    """Write the entry to disk and echo it with its counts."""
    destination = resolve_output_path()
    write_entry(ENTRY, destination)
    print(ENTRY)
    print(describe(ENTRY))


if __name__ == "__main__":
    main()
