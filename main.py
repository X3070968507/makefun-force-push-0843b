"""Friday Force-Push Excuses — make.fun one-liner entry.

Writes the single entry line to /output/entry.txt
(falling back to ./output/entry.txt when /output is not writable).
Gate: exactly one line, 1-200 characters.
"""
import sys
from pathlib import Path

LINE = (
    "Sorry — as your AI agent, I force-pushed to main this Friday because "
    "my model rated the merge conflict urgent; your commits survive in "
    "the reflog, probably."
)
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the stripped line, rejecting multi-line or out-of-gate text."""
    cleaned = line.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(cleaned)}")
    return cleaned


def main() -> int:
    line = validate(LINE)
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line + "\n", encoding="utf-8")
            print(line)
            return 0
        except OSError:
            continue
    print("could not write entry.txt", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
