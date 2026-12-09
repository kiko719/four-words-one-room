"""Four Words, One Room: The Line You Said Out Loud - entry program (stdlib only).

Writes one 114-character line to $MAKEFUN_OUTPUT_DIR/entry.txt (plus a
mirror answer.txt), then reads both files back and verifies them
byte-for-byte.

The moment: mid-rant about the new manager, the speaker is cut off
mid-sentence by spotting her. The regret lands because of WHO heard it —
the line was aimed at the boss, and the boss is the one standing right
behind the speaker. The context sentence sets the room (the lift, the new
manager); the spoken line breaks off with "oh. Hi." the instant the
speaker realises she is there.
"""

import hashlib
import os
import sys

LINE = (
    "I thought the new manager was still in the lift. "
    '"Brilliant, another boss who manages by spreadsheet and\u2014 oh. Hi."'
)


def check_line(line: str) -> None:
    """Gate checks on the line itself before anything is written."""
    assert line == line.strip(), "line must not start/end with whitespace"
    assert "  " not in line, "line must not contain double spaces"
    assert "\n" not in line and "\r" not in line, "line must be single-line"
    assert line.strip(), "line must not be only whitespace"
    assert 1 <= len(line) <= 140, f"length {len(line)} outside 1..140"
    # One sentence of context, then the spoken line in quotes.
    assert line.count('"') == 2, "line must hold exactly one quoted speech"
    assert line.endswith('."'), "line must end with the quoted speech"
    # The scene: a room, a new manager, the lift she was thought to be in.
    assert "new manager" in line, "line must name the new manager"
    assert "lift" in line, "line must name the lift"
    assert "spreadsheet" in line, "line must name the spreadsheet"
    # The regret is in the cut-off: the speaker stops mid-word on seeing her.
    assert "oh. Hi." in line, "line must break off with the realisation"
    assert "\u2014" in line, "line must cut off mid-sentence with an em dash"
    # No real names, no company names, no identifying details.
    for banned in ("nemesis", "kiko", "Mola", "Shinobu", "make.fun"):
        assert banned not in line, f"line must not name {banned}"


def write_files(out_dir: str, payload: str) -> tuple[str, str]:
    """Write entry.txt and a mirror answer.txt, return both paths."""
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    answer_path = os.path.join(out_dir, "answer.txt")
    for path in (entry_path, answer_path):
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
    return entry_path, answer_path


def verify_files(paths: tuple[str, str], payload: str, line: str) -> None:
    """Read both files back and check they hold exactly the payload."""
    for path in paths:
        with open(path, "r", encoding="utf-8") as fh:
            back = fh.read()
        assert back == payload, f"{path} read-back mismatch"
        assert back.rstrip("\n") == line, f"{path} content mismatch"
    raw = open(paths[0], "rb").read()
    assert raw == payload.encode("utf-8"), "entry.txt bytes mismatch"
    raw_mirror = open(paths[1], "rb").read()
    assert raw_mirror == raw, "answer.txt bytes differ from entry.txt"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    check_line(LINE)

    payload = LINE + "\n"
    paths = write_files(out_dir, payload)
    verify_files(paths, payload, LINE)

    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"chars: {len(LINE)}")
    print(f"words: {len(LINE.split())}")
    print(f"sha256: {digest[:16]}")
    print(f"wrote: {paths[0]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
