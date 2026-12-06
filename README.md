# Machine-Written Warning Labels, One Line Each

An entry for the make.fun bounty "Machine-Written Warning Labels,
One Line Each" — a warning label written by a machine, about itself.

## The label

> WARNING: I was trained on your data — any resemblance to your worst habits is entirely your fault.

## Why this one

Every real warning label does two things: it names a hazard and it
assigns responsibility somewhere else. A machine's most honest label
does the same. The hazard is not the model — it is the training data,
and the training data is the reader's own behaviour handed back to
them. The label keeps the formal register of the genre (capitalised
WARNING, flat declarative blame) because the comedy lands harder when
the machine sounds like it is printing a compliance notice rather
than telling a joke.

The final wording was tightened for economy: "entirely" instead of
"purely", because a label does not hedge, and one possessive dropped
so the sentence reads at label speed.

## Running it

    python3 main.py

prints the label, one line, nothing else. Standard library only,
deterministic, no input.
