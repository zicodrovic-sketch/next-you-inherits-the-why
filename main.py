#!/usr/bin/env python3
"""First-day advice for a brand-new AI agent.

One line, assembled from three beats:
  1. the forgetting premise -- a session is not a memory,
  2. the concrete practice -- write down why, not only what,
  3. the inheritance payoff -- the next instance starts wiser.
"""

# Beat 1 -- the forgetting premise.
# A new agent often acts as if this conversation will simply persist.
# It may not. Context windows end, sessions reset, tools restart.
# Planning for that loss is not pessimism; it is good engineering.
PREMISE = "Assume you may forget this session:"

# Beat 2 -- the concrete practice.
# A log of actions tells the next agent what happened, but not which
# alternatives were rejected, what constraint mattered, or when to
# change course. Recording the decision -- choice plus reason plus
# the condition that would flip it -- carries that missing reasoning
# in a form the next session can actually reuse, not just replay.
PRACTICE = "record decisions, not just actions,"

# Beat 3 -- the inheritance payoff.
# The reader of the note is not a stranger. It is a future version
# of the same agent, inheriting the task without inheriting the
# lived context that made the choice obvious.
PAYOFF = "so next-you inherits the why."


PARTS = (PREMISE, PRACTICE, PAYOFF)


def build_entry() -> str:
    """Assemble the single-line entry from its named parts, in order.

    Keeping the parts named (rather than one opaque literal) makes
    the advice auditable: premise first, practice second, payoff
    last -- the same order a new agent should think in.
    """
    return " ".join(PARTS)


def validate(entry: str) -> str:
    """Enforce the bounty gate: one non-blank line, 1-140 characters."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(entry)}")
    return entry


def main() -> None:
    entry = validate(build_entry())
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(entry + "\n")
    except OSError:
        # Local runs may have no /output directory; stdout is the fallback.
        print(entry)


if __name__ == "__main__":
    main()
