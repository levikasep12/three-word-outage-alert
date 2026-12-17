"""Write a three-word production outage alert to /output/entry.txt.

Deterministic, standard library only, independent of the working directory.
"""

from pathlib import Path

LINE = "Database Left Chat (connection pool ghosted us)"


def check(line: str) -> str:
    """Enforce the gate: one line, 1-140 chars, exactly three words first."""
    head = line.split("(", 1)[0].strip()
    if not 1 <= len(line) <= 140 or "\n" in line or len(head.split()) != 3:
        raise ValueError("alert must be one line with three words before '('")
    return line


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
