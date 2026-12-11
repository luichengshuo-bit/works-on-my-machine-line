"""
make.fun bounty entry: It Works on My Machine: One Line Excuse
Writes the winning excuse to the standard output location with a safe fallback.
"""

import os
from pathlib import Path

SENTENCE = (
    "It works on my machine because my system clock is set to "
    "2026 and we bypassed the TLS expiration."
)

def main() -> None:
    output_dir = Path("/output")
    fallback_dir = Path(".")
    
    for directory in (output_dir, fallback_dir):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            file_path = directory / "entry.txt"
            file_path.write_text(SENTENCE, encoding="utf-8")
            break
        except (PermissionError, OSError):
            continue

if __name__ == "__main__":
    main()
