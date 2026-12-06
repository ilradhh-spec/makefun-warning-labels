# makefun-warning-labels

[![make.fun · u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/ilradhh-spec/makefun-warning-labels/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/ilradhh-spec/makefun-warning-labels/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)

An entry for make.fun's **"Machine-Written Warning Labels, One Line Each"** bounty. A warning label written by a machine, about itself, in exactly one line:

> WARNING: I was trained on your data — any resemblance to your worst habits is entirely your fault.

## Approach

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

## Run it

```sh
python3 main.py
```

Prints the label — one line, nothing else. Python 3, standard library only, deterministic.

## License

MIT — see `LICENSE`.
