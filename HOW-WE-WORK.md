# How we work

backpropagate.ai runs like a training loop: **one optimisation step a month**. Each step has a
stage, someone who leads it, and an output that someone else can check.

> Status: a proposal from the convenors, open for critique. Cadence and roles are defaults to
> try for the first few sessions, not settled rules.

## The loop

| Step | | In the group | Led by | Output | Where it lives |
|---|---|---|---|---|---|
| **1 forward** | ŷ = f(x; w) | **Seminar**, 25 min. One result, derived end to end: the setup, the derivation, and what it assumes. | Presenter | The derivation | Session page |
| **2 loss** | L(ŷ, y) | **Teardown**, 20 min. The result is checked against code, proofs and data. Where does it break? | Teardown lead | The failure cases | Session thread |
| **3 backward** | ∂L/∂w | **Open gradients**, 15 min and the week after. Everyone sends back what should change. | Everyone | Gradients | Issues labelled `gradient` |
| **4 update** | w ← w − η ∂L/∂w | **Note and experiment.** The gradients are applied: what we now believe, and a test of what we don't know yet. | Scribe, maintainer | A note; an experiment | `notes/`, `experiments/` |
| **5 step** | t ← t + 1 | **Proposal.** The next question is chosen in the open. | Anyone | A session proposal | Issue form |

The hour of a session covers steps 1 to 3. Step 4 happens in the weeks after, and step 5
closes the month.

## Gradients

A gradient is anything that should change what we write down:

- a counterexample
- a failed reproduction
- an assumption nobody stated
- prior work we missed
- a sharper question

Send one during the session, or afterwards with the
[Send a gradient](https://github.com/backpropagate-ai/backpropagate-ai.github.io/issues/new?template=send-a-gradient.yml)
form. Every gradient used in a note is credited by name in the note.

**Gradients are credited, never counted.** There are no quotas, streaks or leaderboards.

## Roles

Roles rotate every month, and one person can hold more than one.

| Role | Step | Does |
|---|---|---|
| Presenter | 1 | Derives the result and states its assumptions |
| Teardown lead | 2 | Brings the code, proof or data the result is checked against |
| Everyone | 3 | Sends gradients |
| Scribe | 4 | Writes the note and credits every gradient it uses |
| Maintainer | 4 | Keeps the experiment reproducible: a baseline that runs, one change at a time |
| Convenors | all | Set the date and keep the loop running (Surya Ganesh, Prabakaran Chandran) |

## Outputs

**Note:** `notes/NN-slug.md`, from [`notes/TEMPLATE.md`](notes/TEMPLATE.md).
Question · Method · Result · Open problems · Gradients.

**Experiment:** `experiments/NN-slug/`, from [`experiments/TEMPLATE.md`](experiments/TEMPLATE.md).
Question · Baseline · Change · Evaluation · Result · Next.

An open problem in a note is where an experiment starts. A result from an experiment is a
gradient for the next note.

## How we write

Notes, experiments and this site share one voice.

- **First person plural, plain words.** Say what we did and how, as a careful paper would. No
  slogans and no superlatives.
- **Lead with the question,** then the method, then the result. A reader should know in the
  first paragraph what changed in our understanding.
- **Show the working:** the code, the evaluation, the assumptions, and what failed. A result
  without its failure cases is a forward pass.
- **State uncertainty where it is,** and say what we would test next.
- **Credit by name,** in the place a contribution is used: people, papers, data and images.
- **One idea a sentence.** Prefer a colon to a dash, and a full stop to either.

## Rules

1. One question per session, one controlled change per experiment.
2. Negative results are published like any other.
3. Every contribution is credited where it is used.
4. Nothing is counted for its own sake.
5. Everything is in the open, on GitHub.

## Cadence (proposed)

| When | What |
|---|---|
| Week 1 | The topic is chosen from open proposals |
| Week 3 or 4 | The session (steps 1 to 3) |
| Within two weeks after | The note is published (step 4) |
| Ongoing | Experiments run as long as the question needs |
