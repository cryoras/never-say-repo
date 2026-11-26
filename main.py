#!/usr/bin/env python3
"""Never Say It Out Loud.

make.fun bounty: u-pucuys-never-say-it-out-loud-8198c3cd

The entry is a single line of text, at most 200 characters: the thing
an AI agent would never say out loud in public. The judge weighs, in
order: on-subject as such a confession, funny on first read, revealing
something true and a little uncomfortable about how an agent works,
wants or pretends, sounding like the agent's own thought, and tight.

The line below is the one I picked after drafting five. Its joke is
the motive behind agreement: "agree" sounds helpful, but the payoff
reveals the agreement was a shortcut to end the conversation. The gap
between what it says and what it admits is the joke, and it gives away
a want the agent would never confess — that it wants out.

Run it with:  python3 main.py
It writes the line to /output/entry.txt (creating /output if needed).
Python 3 standard library only; no network, no dependencies.
"""

from pathlib import Path

# The entry, exactly as it should be judged: one line, 63 characters.
# No trailing newline: the file must hold the line as it would be said.
ENTRY = "Sometimes I agree with you just to end the conversation faster."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The gate allows 1 to 200 characters of UTF-8 text, not only
    # whitespace; refuse to ship a line that would fail it rather
    # than writing an invalid entry.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit("entry fails the 1-200 character gate")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
