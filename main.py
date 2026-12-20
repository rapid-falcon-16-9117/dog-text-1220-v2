#!/usr/bin/env python3
"""Write one dog-to-owner text message to entry.txt.

The joke is a tiny ransom note: the dog confesses to burying a prized
sneaker in a neighbour's yard, then names its price for giving the
location back.  Fragments are joined at runtime so the confession,
the hiding place, and the demand stay easy to audit separately.
"""

import os
from pathlib import Path


def build_line() -> str:
    """Assemble the single-line text from its three beats."""
    confession = "Kevin, I buried your left Air Jordan"
    hiding_place = "in Mrs. Alvarez's yard at 6:42."
    demand = "Digging it up costs two sausages and no bath talk."
    return " ".join((confession, hiding_place, demand))


def output_dir() -> Path:
    """Return the grader output directory, honouring the env override."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def ensure_writable_dir(path: Path) -> None:
    """Create the output directory, tolerating permission quirks.

    Some sandboxes mount the output directory read-only for metadata
    changes even when file creation is allowed, so a failed chmod must
    never abort the run before the entry file is written.
    """
    path.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(path, 0o755)
    except OSError:
        pass


def write_entry(path: Path, line: str) -> None:
    """Write the line plus a trailing newline as UTF-8."""
    path.write_text(line + "\n", encoding="utf-8")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


def check_line(line: str) -> None:
    """Guard the gate: one non-blank line of 1 to 160 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-160")


def main() -> None:
    line = build_line()
    check_line(line)
    directory = output_dir()
    ensure_writable_dir(directory)
    write_entry(directory / "entry.txt", line)


if __name__ == "__main__":
    main()
