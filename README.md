# write-in

Working out how to write structured information into a cortex.

The reading side of neural interfaces is becoming an engineering problem with
money behind it. The writing side is not: we can put current into cortex on
hundreds of channels and produce percepts, and those percepts stay crude no
matter how many channels are added, because nobody knows the code they are
writing in. That is the problem this repository is about.

## Status

Started December 2026. The starting code and the first entry in `ERRORS.md` were
written with an AI agent. The rule from here: the prediction gets written down
first, an agent can build it, and nothing is claimed as a result until it can be
explained without one.

## The argument

Stimulating one electrode does not activate a tidy patch of cortex. It
activates a sparse, scattered population that the retinotopic map does not
predict. So writing richly is not a channel-count problem, it is a question of
which pattern across which cells corresponds to which experience. That question
can be asked properly in a brain small enough to understand completely, and the
answer tested in a brain large enough to matter.

Programme, in one sentence: **establish the code in a small brain, then test
whether the same principles let you write into a large one.**

## What is here

| Path | What it is |
| --- | --- |
| `analysis/fi_curve.py` | The f-I curve of the simulator's neuron, derived in closed form and measured by integration, so the two can be checked against each other. |
| `analysis/adaptation.py` | A reference spike-frequency adaptation current for a leaky integrate-and-fire neuron, to port into the simulator that lacks one. |
| `notes/position-paper.md` | An outline of the position paper, to be written. |
| `ERRORS.md` | Every time the model does something unpredicted: the prediction, the result, the resolution. |

## Running it

```
python3 analysis/fi_curve.py
python3 analysis/adaptation.py
```

No dependencies. Both print a table and exit.

## Why adaptation first

The fly simulator this work builds on has no spike-frequency adaptation, no
plasticity, no neuromodulation and no slow conductances. Its synaptic current
decays with a 5 ms time constant and its membrane with 20 ms, so nothing in it
can carry information across the hundreds of milliseconds that perceptual
integration takes. Two consequences follow. Strong sustained input runs away
instead of settling, which is visible in the geosmin case above about 50 Hz.
And any experiment about sequential versus simultaneous stimulation will
produce an answer that is really about the integration time constants somebody
typed into the engine.

Adding one adaptation current should fix the first and unblock the second. That
has not been tested in the whole-brain model yet. It is
the first commit for a reason.

## Reading, in order

1. Hodgkin and Huxley 1952, the founding act of quantitative neuroscience.
2. Salzman, Britten and Newsome 1990, current into a motion column changes what a monkey reports seeing.
3. Flesher et al. 2016, a man with a spinal cord injury feels touch on his own hand.
4. Chen, Wang, Fernandez and Roelfsema 2020, letters written into monkey visual cortex on a thousand electrodes.
5. Beauchamp et al. 2020, tracing a shape across electrodes beats flashing them all at once.
6. Fernandez et al. 2021, six months of an array in a blind volunteer, with the thresholds and the safety data.

## Status

Early. Started December 2026.
