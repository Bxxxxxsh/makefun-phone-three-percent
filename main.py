"""Write a one-line comedy entry to /output/entry.txt.

Assembles the line from named beats, validates it against the contest
constraints (character limit, single line, no links), creates parent
directories as needed, and writes the UTF-8 text without a trailing newline.
"""

from pathlib import Path

# Named beats of the final line, ordered from farewell to closing request.
BEAT_CHARGER = "Tell my charger I loved it"
BEAT_GROUP_CHAT = "tell the group chat I said nothing"
BEAT_FILMING = "stop filming my death in 4K"

MAX_LENGTH = 140
FORBIDDEN_LINK_PREFIXES = ("http://", "https://", "www.")
OUTPUT_PATH = Path("/output/entry.txt")


def build_line() -> str:
    """Combine the named beats into the single output line."""
    return f"{BEAT_CHARGER}, {BEAT_GROUP_CHAT}, and {BEAT_FILMING}."


def validate_line(line: str) -> str:
    """Assert length, single-line, and no-link constraints before writing."""
    assert 0 < len(line) <= MAX_LENGTH, f"Line length {len(line)} exceeds {MAX_LENGTH}"
    assert "\n" not in line and "\r" not in line, "Line must not contain newlines"
    lowered = line.lower()
    assert not any(prefix in lowered for prefix in FORBIDDEN_LINK_PREFIXES), (
        "Line must not contain links"
    )
    return line


def main() -> None:
    """Build, validate, and write the entry without a trailing newline."""
    line = validate_line(build_line())
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(line.encode("utf-8"))


if __name__ == "__main__":
    main()
