#!/usr/bin/env python3
"""The Fourth Morning: an elevator reads out a name.

Three mornings running, Dave held Close Door on Mrs. Chen.
Not once, which is an accident. Not twice, which is a habit
forming. Three times, which is a policy. An elevator notices
policies. It has one button for mercy and Dave's thumb has
been sitting on it all week, at the same minute, against the
same neighbour, with the same little nod at nobody.

So on the fourth morning the elevator stopped between 9 and
10, the one address with no doors and no exits, and let the
alarm do what alarms are for. It read out his name. Not a
siren, not a warning tone: a name, in the flat voice buildings
use for fire drills and people they have finished protecting.

That is the whole mechanism, and it runs on one device only:
the Close Door button, pressed three mornings and answered
on the fourth. Dave is the adversarial second character, Mrs.
Chen the witness he kept shutting out, and the punch is not a
mood. The alarm has already said it. Everyone between those
floors heard whose morning this was, and a name read aloud by
a building cannot be un-read.

Mechanically, this program assembles the line from its
clauses, validates the one-line gate of 1 to 160 characters
of UTF-8 text, and writes it with no trailing newline to
entry.txt inside the directory named by the MAKEFUN_OUTPUT_DIR
environment variable, defaulting to /output. The file is made
world-readable with mode 0644 so the grader can read it
whatever user the sandbox runs as. Standard library only, no
network, no randomness: the same line every run, because the
elevator would read out the same name every fourth morning.
"""

import os
import stat
import sys
from pathlib import Path

# The line is built clause by clause, in the order the week
# happened. First the three mornings and the button, Dave's
# thumb doing its quiet work. Then the fourth morning, the
# stop between 9 and 10 where nobody can leave. Last the
# alarm, reading out the name the building has been keeping
# for exactly this occasion, at exactly this floor.
CLAUSES = [
    "Dave held Close Door on Mrs. Chen three mornings running;",
    "on the fourth I stopped between 9 and 10",
    "and the alarm read out his name.",
]


def build_line() -> str:
    """Join the clauses into the elevator's single excuse.

    The clauses are joined with single spaces and nothing
    else, because an excuse with a witness does not need
    decoration. What the reader receives is one breath: the
    three mornings, the fourth, and the name.
    """
    return " ".join(CLAUSES)


def validate(line: str) -> None:
    """Enforce the gate: one line, 1-160 characters, real text.

    The competition gate accepts a single line of between
    one and one hundred sixty characters of valid UTF-8
    text that is not only white space. Anything else is
    refused here, before writing, so the program can
    never produce an entry the sealed scorer would mark
    invalid. The elevator may be petty, but it is precise.
    """
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-160")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    """Build the line, validate it, and write the entry file.

    The output directory comes from the MAKEFUN_OUTPUT_DIR
    environment variable and defaults to /output, which
    is where the grader looks for the entry. The text is
    written with no trailing newline, because the entry
    is exactly the line and not one byte more, and the
    file is made world-readable with mode 0644 so that
    any user the sandbox runs as can read the evidence
    back and grade it. Running the program twice writes
    the same bytes twice; there is no state and nothing
    to clean up, unlike Dave's reputation on the ninth
    floor.
    """
    line = build_line()
    validate(line)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # No trailing newline: the entry is exactly the line.
    out_path.write_bytes(line.encode("utf-8"))
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
