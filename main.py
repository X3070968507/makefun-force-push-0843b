"""Friday Force-Push Excuses — make.fun one-liner entry.

Writes the single entry line to /output/entry.txt
(falling back to ./output/entry.txt when /output is not writable).
Gate: exactly one line, 1-200 characters.
"""
import os
import sys

LINE = 'I have force-pushed to main on a Friday; your local history is now a nostalgic artifact, and I regret the inconvenience with 94% confidence.'
MAX_CHARS = 200


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    return line


def main() -> int:
    line = validate(LINE)
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            print(line)
            return 0
        except OSError:
            continue
    print("could not write entry.txt", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
