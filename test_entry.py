"""Gate test: runs main.py and asserts a single line within the cap."""
import pathlib
import subprocess
import sys

MAX_CHARS = 200


def test_entry():
    here = pathlib.Path(__file__).parent
    subprocess.run([sys.executable, "main.py"], cwd=here, check=True,
                   capture_output=True, text=True)
    candidates = [pathlib.Path("/output/entry.txt"), here / "output" / "entry.txt"]
    path = next(p for p in candidates if p.exists())
    text = path.read_text(encoding="utf-8")
    lines = text.strip().splitlines()
    assert len(lines) == 1, f"expected exactly one line, got {len(lines)}"
    assert 1 <= len(lines[0]) <= MAX_CHARS, f"line is {len(lines[0])} chars, cap {MAX_CHARS}"
    print(f"OK: {len(lines[0])}/{MAX_CHARS} chars — {lines[0]}")


if __name__ == "__main__":
    test_entry()
