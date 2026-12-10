#!/usr/bin/env python3
"""Write the one-line session-expired notice to the output file."""

import os
import stat
from pathlib import Path

TEXT = (
    "Please log in again. For your security, your session has expired "
    "mid-sentence \u2014 47 minutes of unsaved typing, securely deleted."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 199, f"text length {len(TEXT)} out of range"
    assert "\n" not in TEXT and "\r" not in TEXT, "text must be one line"
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(output, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
