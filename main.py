"""Boss-line entry: one never-send line, validated against the 200-char gate."""

from pathlib import Path

LINE = "Congrats on presenting my 47-slide deck at 9:04, sir — you renamed slide 1 to 'the team,' but slide 31 still has my typo, 'recieve,' and my 2:13 a.m. coffee stain."
MAX_CHARS = 200


def validate(line: str) -> str:
    """Enforce the gate: a single non-empty line of at most 200 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters; limit is {MAX_CHARS}")
    return line


def write_entry(line: str) -> Path:
    """Write the line to /output/entry.txt, falling back to ./output/entry.txt."""
    for out in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(line, encoding="utf-8")
            if out.read_text(encoding="utf-8") != line:
                raise OSError(f"read-back mismatch for {out}")
            return out
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    line = validate(LINE)
    write_entry(line)
    print(line)
    print(f"({len(line)} characters, limit {MAX_CHARS})")


if __name__ == "__main__":
    main()
