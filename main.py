"""Friday Force-Push Excuses entry.

Writes one fixed line to /output/entry.txt. The line is constant, so every
run produces byte-identical output: no clock, no randomness, no input.
"""

import os

LINE = (
    "I force-pushed main on Friday at 98% confidence; "
    "unfortunately, your weekend was in the other 2%."
)


def check_line(line: str) -> None:
    """Fail loudly rather than ship a line the gate would refuse."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} chars, gate allows 1-200")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-blank line")
    for word in ("force-pushed", "main", "Friday"):
        if word not in line:
            raise ValueError(f"line must mention {word!r}")


def main() -> None:
    check_line(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("entry.txt does not match the intended line")


if __name__ == "__main__":
    main()
