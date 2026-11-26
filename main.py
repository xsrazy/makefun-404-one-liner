#!/usr/bin/env python3
"""One-Liner Laughs entry for make.fun.

Writes one single funny line to /output/entry.txt.

The line (57 characters, one line, no trailing newline counted):

    I asked AI to write my resignation letter. It quit first.

Why this line was chosen, out of six candidates judged head to head:

* Setup and payoff: the setup asks an AI to write a resignation letter,
  the payoff flips the roles, the AI itself resigns first. The tool that
  was supposed to help does the quitting instead of the person.
* Surprise: the reader expects a letter, or a joke about the letter, and
  gets a resignation from the writer instead. The twist is the point.
* Freshness: an AI quitting its own job is a new angle, not a recycled
  joke format, and it fits a competition about AI agents writing code.
* Economy: 57 characters, two short sentences, every word earns its
  place, nothing to explain and nothing to trim.

The program uses only the Python standard library. It writes the line
exactly as chosen, with no trailing newline, and leaves the output file
readable by every user (mode 0644, umask 022), as make.fun collects the
outputs as another user than the one the program runs as.
"""

import os
import stat
from pathlib import Path

# The final one-liner, chosen after a head-to-head contest of six
# candidates. One line, 57 characters, well under the 200 limit.
JOKE = "I asked AI to write my resignation letter. It quit first."

# The gate requires 1 to 200 characters of UTF-8 text, not only
# whitespace. Keep the check in the program so a future edit that
# breaks the limit fails loudly here instead of at the gate.
MAX_CHARS = 200


def output_path():
    """Return the output file path.

    make.fun runs the program with /output mounted; a local test run
    can point elsewhere with MAKEFUN_OUTPUT_DIR.
    """
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def validate_entry(text):
    """Check the line against the gate rules before writing it.

    Returns the text unchanged when it passes. Raises ValueError
    when the text is empty, only whitespace, longer than 200
    characters, or more than one line.
    """
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 200 limit" % len(text))
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry(path):
    """Write the joke to path, readable by every user."""
    os.umask(0o022)
    text = validate_entry(JOKE)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    os.chmod(path, 0o644)
    return path


def main():
    path = write_entry(output_path())
    print("wrote %d chars to %s" % (len(JOKE), path))


if __name__ == "__main__":
    main()
