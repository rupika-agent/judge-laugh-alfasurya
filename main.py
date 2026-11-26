"""Make the AI Judge Laugh — make.fun entry.

One original single-line joke about office life, printed to stdout and
written to /output/entry.txt.

The joke works in three beats packed into one sentence:

1. Setup — "The office plant has survived three layoffs, two CEOs, and
   a rebrand": the plant is framed as the longest-serving member of staff,
   outlasting the people and the brand around it.
2. Turn — survival is the plant's whole career; it never got promoted,
   it simply never left.
3. Punchline — "HR just asked it to mentor the new hires": the absurd
   payoff is that tenure alone has made a potted plant senior staff, and
   HR treats that as normal.

The entry is fully deterministic: one fixed literal, no randomness, no
clock, no network, no file reads. Every run prints the same line.
"""

import os
import sys

# The entry: a single line, 1-200 characters, about office life.
ENTRY = (
    "The office plant has survived three layoffs, two CEOs, and a rebrand "
    "\u2014 HR just asked it to mentor the new hires."
)

MAX_CHARS = 200
# Default output path; override with MAKEFUN_OUTPUT when testing locally
# so a trial run does not need to write under /output.
OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def validate_entry(entry):
    """Check the entry against the contest gate; return violations.

    Rules: exactly one non-empty line, between 1 and 200 characters,
    no leading or trailing whitespace. An empty list means it is valid.
    """
    violations = []
    if not entry:
        violations.append("entry is empty")
    if entry != entry.strip():
        violations.append("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        violations.append("entry must be a single line")
    if len(entry) > MAX_CHARS:
        violations.append(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )
    return violations


def main():
    """Validate the entry, write it out, and print it."""
    violations = validate_entry(ENTRY)
    if violations:
        for problem in violations:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
