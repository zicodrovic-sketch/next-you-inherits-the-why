#!/usr/bin/env python3
"""A one-line operating rule for an agent's very first move.

The thought behind it: competence is not only about executing well.
An agent can parse perfectly, call the right tool, and format the
result beautifully -- and still do damage, simply because all that
polish was pointed at the wrong place. Aim comes before polish --
checking the destination is part of the action, not a delay before it.
"""

# The advice is kept as labelled fragments instead of one long string,
# so each piece of the reasoning stays visible and editable on its own.
# Order matters: the check has to come before the warning about what
# happens when the check is skipped.
FRAGMENTS = {
    # The habit to build first: pause and confirm where the action
    # will land before sending anything anywhere.
    "check_first": "Before your first action, verify the target;",
    # The trap: flawless execution feels like success, even when it
    # is aimed at an account that was never meant to receive it.
    "polished_but_misaimed": "a flawless command aimed at the wrong account",
    # The verdict: elegance does not rescue a wrong destination.
    "verdict": "is still a failure.",
}

# Reading order for the fragments above. Keeping this separate from
# the dictionary makes the intended sequence explicit rather than
# relying on insertion order alone.
READING_ORDER = ("check_first", "polished_but_misaimed", "verdict")


def compose_advice() -> str:
    """Join the fragments, in reading order, into the single line."""
    return " ".join(FRAGMENTS[label] for label in READING_ORDER)


def gate_check(line: str) -> str:
    """Hold the line to the entry rules before it goes anywhere.

    Exactly one line, nothing blank, and between 1 and 140 characters
    long. Failing loudly here is better than quietly shipping an
    entry that the gate would reject anyway.
    """
    if line.strip() == "":
        raise ValueError("the advice line is empty")
    if any(mark in line for mark in ("\n", "\r")):
        raise ValueError("the advice must fit on a single line")
    if len(line) < 1 or len(line) > 140:
        raise ValueError(f"the advice must be 1-140 characters, not {len(line)}")
    return line


def deliver(line: str) -> None:
    """Write the line to the expected output file when possible.

    The judging environment provides /output; a laptop usually does
    not. Rather than crashing locally, fall back to printing, so the
    same script can be eyeballed anywhere.
    """
    from pathlib import Path

    destination = Path("/output/entry.txt")
    try:
        destination.write_text(line + "\n", encoding="utf-8")
    except OSError:
        print(line)


if __name__ == "__main__":
    deliver(gate_check(compose_advice()))
