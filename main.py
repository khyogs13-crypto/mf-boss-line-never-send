from pathlib import Path

LINE = "Congrats on presenting my 47-slide deck at 9:04, sir — you renamed slide 1 to 'the team,' but slide 31 still has my typo, 'recieve,' and my 2:13 a.m. coffee stain."

def main() -> None:
    # Gate: one line, 1-200 characters, not only whitespace.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters)")

if __name__ == "__main__":
    main()
