"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line to /output/entry.txt.
The line aims for the judge's brief in order: a real one-line OOO a
person would actually set, warm and human on first read, a gentle
laugh without meanness, a voice that belongs to someone specific,
and readable at a glance on a phone screen.

Design notes:
- "Away until Monday" anchors it as a genuine auto-reply and gives
  the sender the one fact they need: when normal service resumes.
- "losing gracefully to my toddler" is the specific, self-deprecating
  image: an absent colleague who is clearly present somewhere else,
  and happily outmatched there.
- "if it's urgent, text me" keeps the door open, which is what makes
  an OOO usable rather than a wall.
- "between snack negotiations" lands the joke last, where it is
  remembered, and it is kind: nobody is mocked except the author.
"""

from pathlib import Path

# The entry: one line, well inside the 1-120 character gate.
ENTRY = (
    "Away until Monday, losing gracefully to my toddler; "
    "if it's urgent, text me — I'll reply between snack negotiations."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 120


def validate(text: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must have no stray or doubled spaces")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    # UTF-8 encodability is part of the gate; prove it here.
    text.encode("utf-8")
    return text


def main() -> None:
    line = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    print(line)
    print(f"({len(line)} characters, gate: 1-{MAX_CHARS})")


if __name__ == "__main__":
    main()
