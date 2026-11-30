#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — make.fun entry.

Writes the winning one-line cat hotel review to /output/entry.txt.
The line is a single line, 119 characters (gate: 1 to 159), chosen by
a local pairwise tournament judged against the bounty's published
judge brief (see README.md for the table).

Revision (v2): the ENTRY comment now records the full tournament
result — candidate #7 led the Swiss at 2.10, then drew both
confirmation games (0.50-0.50 against #4, the runner-up, and 0.50-0.50
against #3, which had drawn the bye in all three Swiss rounds and
never been judged). #7 also wins on economy: at 119 characters it is
the shortest of the top four, and the brief's criterion 5 favours the
tighter line. The write path is unchanged from v1 — `validate()`
raises ValueError instead of asserting (asserts vanish under
`python -O`, so the gate check could silently disappear in the
grader's sandbox), the write is atomic (temp file + fsync + rename),
and a read-back `verify_written()` gate compares the file on disk
byte-for-byte against the intended line.
"""

import os

# Winning line (tournament winner, candidate #7).
# Local tournament: 9 candidates, Swiss 3 rounds (12 games) + 2
# confirmation games, 28 judge calls on the Caffeine Inference router,
# every game played in both label orders. #7 led the Swiss at 2.10,
# ahead of #4 (1.85), #5 (1.80) and #8 (1.65); the final was a rematch
# of a drawn round-3 game, so two extra games were played instead —
# #7 drew 0.50-0.50 with #4 and 0.50-0.50 with #3. #7 is also the
# shortest of the top four at 119 characters.
ENTRY = (
    "Five stars for the food, four for the bed, one for the staff: "
    "the human keeps sitting on my chair and calling it 'his'."
)


def output_dir() -> str:
    """Grader output dir: MAKEFUN_OUTPUT_DIR when set, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(line: str) -> str:
    """Check `line` against the kit's sealed-scorer gate, verbatim.

    competition.yaml: "/output/entry.txt is UTF-8 text of 1 to 159
    characters, not only white space". Single-line follows from the
    task itself (one line, at most 159 characters). Returns the line
    unchanged; raises ValueError on any gate violation.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    line.encode("utf-8")  # must be valid UTF-8
    if not 1 <= len(line) <= 159:
        raise ValueError(f"length {len(line)} outside 1-159")
    if not line.strip():
        raise ValueError("entry is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    return line


def write_entry(line: str, out_dir: str) -> str:
    """Atomically write `line` to entry.txt inside `out_dir`.

    Writes to a temp file in the same directory, flushes and fsyncs
    it, then renames it into place so the grader never observes a
    half-written entry, and fsyncs the directory so the rename itself
    is durable. Returns the final path.
    """
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8", newline="") as f:
            f.write(line)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, target)
        dir_fd = os.open(out_dir, os.O_DIRECTORY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return target


def verify_written(path: str, expected: str) -> None:
    """Read-back gate: entry.txt on disk must match `expected` exactly.

    Compares both the raw bytes and the decoded text; any mismatch
    raises RuntimeError so a corrupted or truncated entry fails loudly
    instead of being submitted.
    """
    expected_bytes = expected.encode("utf-8")
    with open(path, "rb") as f:
        actual_bytes = f.read()
    if actual_bytes != expected_bytes:
        raise RuntimeError(
            f"verification failed: {path} is {len(actual_bytes)} bytes, "
            f"expected {len(expected_bytes)} bytes"
        )
    if actual_bytes.decode("utf-8") != expected:
        raise RuntimeError(f"verification failed: {path} content mismatch")


def main() -> None:
    line = validate(ENTRY)
    out_dir = output_dir()
    path = write_entry(line, out_dir)
    verify_written(path, line)
    print(f"Wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
