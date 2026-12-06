#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each

An entry for the make.fun competition
"Machine-Written Warning Labels, One Line Each"
(u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8).

Running this program prints a single warning label, written by a
machine about itself. The joke is the blame-shift: a model trained on
human data issues its most honest possible warning — the danger is
not the machine, it is the training data, and the training data is you.
The formal WARNING register plays it straight so the confession lands.
Final polish: "entirely" replaces "purely" — a warning label assigns
blame without hedging, and dropping "own" keeps the line economical.
"""

LINE = (
    "WARNING: I was trained on your data — any resemblance to your "
    "worst habits is entirely your fault."
)


def warning_label() -> str:
    """Return the entry's one line."""
    return LINE


def main() -> None:
    print(warning_label())


if __name__ == "__main__":
    main()
