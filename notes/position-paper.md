# Writing into cortex: what is known, what limits it, what I intend to do

Draft 0. Rewrite every December. Five pages is the target, not ten.

## 1. The asymmetry

Reading from cortex and writing to it are not the same problem reversed. State
the asymmetry quantitatively: channel counts, information rates measured in
both directions, and what each buys. The optic nerve carries on the order of
100 Mbps; no stimulation method approaches it.

## 2. What has been achieved

- Salzman 1990: microstimulation biases a perceptual judgement.
- Flesher 2016: localised, "possibly natural" touch in a human.
- Chen 2020: shapes and letters recognised, 1024 electrodes, monkey V1 and V4.
- Beauchamp 2020: sequential tracing produces form where simultaneous activation does not.
- Fernandez 2021: six months in a blind volunteer, with thresholds and safety.

Draw the line through them: every advance came from a better *pattern*, not
from more electrodes.

## 3. The limit, stated precisely

One electrode activates a sparse scattered population, not a patch. Percepts do
not compose the way the retinotopic map implies. Therefore the binding
constraint is ignorance of the code, not channel count. Support this with the
numbers from section 1 rather than by assertion.

## 4. What I intend to contribute

Three things, in order of how soon they can exist.

1. A whole-brain write-capacity map in a model small enough to understand
   completely: bits per second injectable per region before the downstream
   representation saturates, against read capacity at the same site. No such
   map exists for any animal.
2. The sequential versus simultaneous question asked in a brain with no cortex,
   to find out whether Beauchamp's effect is cortical or general. This requires
   slow dynamics the current model lacks, which is itself the first result.
3. A clinical count: how many people in a defined region would be candidates
   for a write-in device, and what stops them reaching a trial. This is the
   piece that needs a clinician rather than a modeller, and it does not exist.

## 5. What would falsify the approach

Say plainly what result would make this programme wrong. If sequential and
simultaneous stimulation turn out to be indistinguishable once the model has
realistic slow dynamics, the hypothesis that the effect is general fails, and
that is worth publishing too.

## Sources

To fill. Every claim in sections 1 to 3 carries a citation before this leaves
the repository.
