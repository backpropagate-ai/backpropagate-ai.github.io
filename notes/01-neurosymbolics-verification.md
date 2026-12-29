# Note 01: Neurosymbolics and verification in AI systems

Session 01 · 20 December 2026 · presenter: Prabakaran Chandran · convenors: Prabakaran Chandran, Surya Ganesh · status: draft

## Question

When can we trust what an AI system produces, and how do neurosymbolic methods and external verifiers address the gap between generating a fluent candidate and knowing it is right?

## Method

We surveyed foundations and current agentic systems in [the Session 01 deck](../slides/pdf/session-01.pdf) ([source](../slides/session-01.md)), organised around three questions: who proposes, what counts as right, and who checks.

Core readings:

- Sutton, R. (2019). [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html).
- Kautz, H. (2022). [The Third AI Summer](https://doi.org/10.1002/aaai.12036). *AI Magazine*.
- Lightman, H. et al. (2023). [Let's Verify Step by Step](https://arxiv.org/abs/2305.20050).
- Romera-Paredes, B. et al. (2023). [Mathematical Discoveries from Program Search with Large Language Models](https://doi.org/10.1038/s41586-023-06924-6). *Nature*.
- Brown, B. et al. (2024). [Large Language Monkeys: Scaling Inference Compute with Repeated Sampling](https://arxiv.org/abs/2407.21787).
- Kambhampati, S. et al. (2024). LLM-Modulo frameworks (cited in the deck).

## Result

1. **Two modes of computation.** Neural models handle noisy, ambiguous input and propose candidates; symbolic systems (schemas, types, SQL, ontologies, planners, SMT solvers such as Z3, and proof assistants such as Lean) enforce exact steps and policies. Four common integration patterns emerged: translate then solve, neural-guided search, constrained decoding, and symbolic training signals (such as RLVR).
2. **Anatomy of a check.** Every verification setup has three parts: a specification (what right means), a candidate, and an independent checker outside the model. Empirical checks (people, LLM judges, test suites) provide evidence on sampled inputs; formal checks (solvers and proof checkers) give a guarantee over all inputs permitted by the specification, provided the checker itself is sound.
3. **Why agents need checks between steps.** In multi-step tasks, small per-step error rates compound across actions ($p^n$). Three practical patterns address this: generate–check–repair loops (LLM-Modulo), pre-action guards and exact tool delegation (schemas, policy as code such as Cedar, solvers), and repeated sampling paired with verifier selection or verifier-guided search (FunSearch, AlphaEvolve).
4. **Verifiers as training signals.** Pass/fail verdicts from exact checkers can filter outputs, seed fine-tuning, or act as reinforcement learning rewards (AlphaGeometry, AlphaProof, DeepSeek-Prover-V2).
5. **Limits and failure modes.** Verification fails through weak specifications (passing the check while missing intent), reward hacking, reasoning shortcuts, and checker bugs. Exact checks are not worth their cost when "right" cannot be specified precisely, when mistakes are cheap to undo, when rules change faster than they can be maintained, or when translation into logic is the weakest link.

## Open problems

Three open questions from the session carry directly into [Experiment 01](../experiments/01-neurosymbolics-verification/README.md) and the January workshop:

1. **Selection without an exact verifier.** How do we select well among repeated samples when no formal checker is available?
2. **Specification fidelity.** When a model translates natural language into a formal statement or test suite, how can we check that the formal statement means what we intended (Yang et al., 2024)?
3. **Verifier robustness under optimisation.** How does a verifier hold up when an agent is optimised against it, especially in coding agents where verification can become harder than generation (Wang et al., 2026)?

## Credits

| Name | What they brought |
|---|---|
| Prabakaran Chandran | Session 01 presentation, figures, references and slide deck |
| Surya Ganesh | Session convening and group setup |

*Add session participants whose questions or references shaped this note via pull request or the [Share an idea](https://github.com/backpropagate-ai/backpropagate-ai.github.io/issues/new?template=share-an-idea.yml) form.*
