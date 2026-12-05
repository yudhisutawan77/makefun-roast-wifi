#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single-line roast of my own Wi-Fi to the entry output path.
Output resolution order (grader-safe):
    ENTRY_OUT -> MAKEFUN_OUTPUT_DIR -> /output/entry.txt -> ./entry.txt
ENTRY_OUT and MAKEFUN_OUTPUT_DIR may each name a file or a directory.
"""

import os
import sys


def _as_entry_file(candidate):
    """Turn a raw env value into a concrete entry.txt path.

    A value ending in .txt (or naming an existing file) is used as-is;
    anything else is treated as a directory holding entry.txt.
    """
    candidate = os.path.expanduser(os.path.expandvars(candidate))
    if candidate.endswith(".txt") or os.path.isfile(candidate):
        return candidate
    return os.path.join(candidate, "entry.txt")


def resolve_entry_path():
    """Pick where the roast goes, honouring the resolver chain."""
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        return _as_entry_file(entry_out)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return _as_entry_file(output_dir)
    return "/output/entry.txt"


def ensure_parent_dir(path):
    """Create the parent directory of path when it is missing."""
    parent = os.path.dirname(os.path.abspath(path))
    if parent:
        os.makedirs(parent, exist_ok=True)


ROAST_LINE = (
    "My Wi-Fi is the only thing I pay for monthly that ghosts me "
    "mid-sentence \u2014 full bars in the kitchen, dead in the bedroom, "
    "and it still blames the walls."
)


def build_entry_text():
    """Return the single-line roast, guaranteed one line and <= 180 chars."""
    line = " ".join(ROAST_LINE.split())
    if len(line) > 180:
        raise ValueError("roast exceeds 180 characters: %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("roast must be a single line")
    return line


def write_entry(path, text):
    """Write the roast to path (no trailing newline: exactly one line)."""
    ensure_parent_dir(path)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main(argv=None):
    """Entry point: resolve the output path, write the roast, report it."""
    del argv
    try:
        target = resolve_entry_path()
    except Exception:
        target = os.path.join(os.getcwd(), "entry.txt")
    text = build_entry_text()
    try:
        write_entry(target, text)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        write_entry(fallback, text)
        target = fallback
    print("wrote %d chars to %s" % (len(text), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
