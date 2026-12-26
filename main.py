"""The Self-Timer

Drafts considered included No Exit (a roundabout navigator) and Bedtime
Betrayal (a toothbrush). The Self-Timer won because the countdown makes
the phone's remaining lifespan the unit of comedy.

Revision note — Cut the countdown short at nine so the phone has just
enough time to yell "SMILE!"
"""

import os
from pathlib import Path

ENTRY = "Group photo in ten… nine… oh, I don't have ten. SMILE!"
LIMIT = 160


def main():
    count = len(ENTRY)
    assert 0 < count < LIMIT, f"Entry must be under {LIMIT} characters."

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

    print(ENTRY)
    print(f"{count}/{LIMIT} characters. 1% battery. 0 retakes.")


if __name__ == "__main__":
    main()
