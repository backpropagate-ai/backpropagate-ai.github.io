# Experiment 01: Verification and repair on an open problem from Session 01

From Session 01 · maintainer: TBD · status: in preparation

## Question

To be finalised from the three open problems in [Note 01](../../notes/01-neurosymbolics-verification.md) ahead of Session 03 (January 2027). Candidate questions:

1. **Counterexample-guided repair:** Given a fixed attempt budget, does returning a breaking input (from property testing or a solver) improve repair rate over returning only pass/fail?
2. **Specification drift:** When a model writes both a specification (or test suite) and a candidate solution, how often does the candidate pass the generated check while failing a held-out reference check?
3. **Selection without an exact verifier:** On repeated samples ($k$ attempts), how far do property tests and learned judges close the gap between pass@1 and pass@$k$?

## Baseline

Pending selection of one question above. The baseline must run reproducibly on a laptop, a free notebook, or minimal cloud compute, with exact command, dataset and seed recorded here before any change is tested.

## Change

One controlled change on top of the reproducing baseline (decided once the question and baseline are locked).

## Evaluation

Metrics to decide before running:

- Coverage at $k$ attempts (pass@$k$)
- Selection accuracy (how often the verifier picks a genuinely correct candidate)
- False-pass rate (how often the verifier accepts an incorrect candidate)

## Result

Not yet run. Both positive and negative results will be published here.

## Next

Pick one candidate question and assign a maintainer in Slack (`#experiments`) or via [Share an idea](https://github.com/backpropagate-ai/backpropagate-ai.github.io/issues/new?template=share-an-idea.yml), then build the reproducing baseline for the Session 03 workshop.
