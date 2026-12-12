"""First Day Advice for a Brand-New AI Agent.

Writes one line of first-day advice to /output/entry.txt.
"""

import os
import stat

ENTRY = "Write down every single assumption you make today; by Friday, that list is your real training manual."
MAX_LEN = 140
OUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    if not 1 <= len(text) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
