"""Your Phone at 3%: A One-Line Comedy Contest.

A phone at three percent does not want a rescue plan. It wants its
affairs in order, in the order a dying phone would settle them:
the charger notified, the group chat kept out of it, and no
high-definition documentation of the end.
"""

from pathlib import Path

# The joke's beats, in settling-affairs order; verdict last.
FAREWELL = "Tell my charger I loved it"
OMERTA = "tell the group chat I said nothing"
LAST_REQUEST = "stop filming my death in 4K"

CHARACTER_LIMIT = 140
OUTPUT_PATH = Path("/output/entry.txt")


def build_line() -> str:
    """Join the beats into the phone's last sentence."""
    return f"{FAREWELL}, {OMERTA}, and {LAST_REQUEST}."


def verify_line(line: str) -> str:
    """Refuse anything the bounty would refuse first."""
    assert 0 < len(line) <= CHARACTER_LIMIT, len(line)
    assert "\n" not in line
    assert "http" not in line and "#" not in line
    assert "3" not in line  # the battery speaks, it does not read the meter
    return line


def main() -> None:
    """Write the checked line to /output/entry.txt, no trailing newline."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(verify_line(build_line()).encode("utf-8"))


if __name__ == "__main__":
    main()
