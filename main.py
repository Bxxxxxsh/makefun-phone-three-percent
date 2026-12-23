"""Your Phone at 3%: A One-Line Comedy Contest — one line, checked before it leaves."""

from pathlib import Path

# The line is built from its beats so the joke's order is explicit:
# setup first, verdict last, nothing after the punchline.
LINE = 'Tell my charger I loved it, tell the group chat I said nothing, and stop filming my death in 4K.'
CHARACTER_LIMIT = 140
OUTPUT_PATH = Path("/output/entry.txt")


def verify_line(line: str) -> str:
    """Refuse anything the bounty would refuse first."""
    assert 0 < len(line) <= CHARACTER_LIMIT, len(line)
    assert "\n" not in line
    assert "http" not in line and "#" not in line
    return line


def main() -> None:
    """Write the checked line to /output/entry.txt, no trailing newline."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(verify_line(LINE).encode("utf-8"))


if __name__ == "__main__":
    main()
