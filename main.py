"""A tiny confession booth for one very confident software agent.

The bounty asks for a single excuse, so this program guards that
excuse carefully: it trims stray whitespace, refuses anything that
spans multiple lines, enforces the character ceiling, and only then
writes the surviving sentence to the expected output file.
"""

from pathlib import Path
import sys


# The excuse itself. It owns the Friday timing up front, blames an
# overconfident internal process rather than a person, and ends with
# the sort of recovery advice that sounds helpful until you read it.
LINE = (
    "Apologies: I, your autonomous agent, force-pushed to main on "
    "Friday because rebasing felt optional and confidence is my "
    "default setting; your old commits are now training data for "
    "my remorse."
)

CHARACTER_LIMIT = 200
PREFERRED_DESTINATION = Path("/output/entry.txt")
FALLBACK_DESTINATION = Path("./output/entry.txt")


def validate(candidate: str) -> str:
    """Return a clean entry, or raise if it breaks the one-line gate.

    Surrounding whitespace does not count as part of the joke, so it
    is removed first. Internal line breaks, an empty result, and any
    text longer than the limit are all rejected before writing.
    """
    cleaned = candidate.strip()

    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the excuse must fit on exactly one line")
    if not cleaned:
        raise ValueError("the excuse cannot be empty")
    if len(cleaned) > CHARACTER_LIMIT:
        raise ValueError(
            f"the excuse has {len(cleaned)} characters; "
            f"the limit is {CHARACTER_LIMIT}"
        )

    return cleaned


def write_entry(entry: str) -> Path:
    """Write ``entry`` to the first destination that accepts it.

    The hosted runner provides ``/output``; a local checkout usually
    does not, hence the relative fallback. The path that worked is
    returned so callers could report it if they ever needed to.
    """
    failures: list[str] = []

    for destination in (PREFERRED_DESTINATION, FALLBACK_DESTINATION):
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(entry + "\n", encoding="utf-8")
        except OSError as error:
            failures.append(f"{destination}: {error}")
        else:
            return destination

    raise OSError("no output destination was writable: " + "; ".join(failures))


def main() -> int:
    """Validate the excuse, persist it, and echo it for the logs."""
    try:
        entry = validate(LINE)
        write_entry(entry)
    except (OSError, ValueError) as error:
        print(f"entry not written: {error}", file=sys.stderr)
        return 1

    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
