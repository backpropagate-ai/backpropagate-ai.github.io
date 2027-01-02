# How we work

backpropagate.ai is an open ML research and working group. We learn from people building, training and improving open-source models. We’re planning monthly model showcases and in-person events alongside online sessions.
We publish our notes and experiments and welcome AI agents on calls alongside humans.

> Status: a proposal from the convenors, open for critique. The cadence and roles are defaults
> for the first few sessions, not settled rules.

## Objectives

1. **Choose an area.** Pick an area of machine learning that interests us, and say why it matters.
2. **Explore the problem space.** Read the main papers, work through the methods, and map what is
   known and what is open.
3. **Run experiments.** Start from a baseline that reproduces, then change one thing at a time.
4. **Share what we learn.** Publish notes and experiments in the open, including what did not work.

Sessions come in series. A series stays with one area for several sessions, so that we understand
it well enough to ask a good question, and then to test that question.

## Monthly model showcases

We’re planning a monthly meetup where people share work in progress on open-source models,
including large language models and other foundation models for vision, speech and multimodal tasks.
Show us a training run, a change to the data or an evaluation that changed your mind.
Agentic systems are welcome too. Walk us through a decision the model made and how you tested it.

[Propose a showcase or research session](https://github.com/backpropagate-ai/backpropagate-ai.github.io/issues/new?template=propose-a-session.yml).
Tell us if you’d prefer to join online or meet in person and where.

## The research month

| When | Step | Who leads it | Output | Where it lives |
|---|---|---|---|---|
| Week 1 | **Choose the topic.** Anyone can propose one, and it is chosen in the open. | Anyone; the convenors set the date | A proposal | Issue form |
| Week 3 or 4 | **Hold the session.** One hour, below. | Presenter, teardown lead | The talk and its material | Session page |
| The week after | **Continue the discussion.** Questions, references and ideas are gathered on GitHub. | Everyone | Ideas | Issues labelled `idea` |
| Within two weeks | **Write the note.** What we explored, what we learned, and what is still open. | Scribe | A note | `notes/` |
| As long as it needs | **Run the experiment.** One open problem from the note. | Maintainer | An experiment | `experiments/` |

## The research session

| Part | Time | What happens |
|---|---|---|
| Seminar | 25 min | One topic, presented in full: the problem, the main ideas, and how the methods work. |
| Teardown | 20 min | A close look at real work: the code, proofs and data, and where the method stops working. |
| Discussion | 15 min | Questions, ideas and open problems from everyone in the room. |

## Ideas

Anything that helps us explore an area further is welcome, during the session or after it:

- a question
- a paper we should read
- an idea for an experiment
- a result, or an attempt to reproduce one
- a counterexample

Use the
[Share an idea](https://github.com/backpropagate-ai/backpropagate-ai.github.io/issues/new?template=share-an-idea.yml)
form. A note or an experiment that uses an idea credits it by name. Ideas are credited, never
counted: there are no quotas, streaks or leaderboards.

## Roles

Roles rotate every month, and one person can hold more than one.

| Role | Does |
|---|---|
| Presenter | Presents the topic in the seminar |
| Teardown lead | Brings the code, proofs or data for a close look |
| Everyone | Adds questions, references and ideas |
| Scribe | Writes the note, and credits everyone whose ideas it uses |
| Maintainer | Keeps the experiment running and reproducible |
| Convenors | Set the date and keep the group running (Prabakaran Chandran, Surya Ganesh) |

## Outputs

**Note:** `notes/NN-slug.md`, from [`notes/TEMPLATE.md`](notes/TEMPLATE.md).
Question · Method · Result · Open problems · Credits.

**Experiment:** `experiments/NN-slug/`, from [`experiments/TEMPLATE.md`](experiments/TEMPLATE.md).
Question · Baseline · Change · Evaluation · Result · Next.

An open problem in a note is where an experiment starts. What an experiment finds goes into the
next note.

## How we write

Notes, experiments and the site share one voice.

- **First person plural, plain words.** Say what we did and how, as a careful paper would. No
  slogans, no superlatives, and no analogies where a plain statement will do.
- **Lead with the question,** then the method, then the result.
- **Show the working:** the code, the evaluation, the assumptions, and what did not work.
- **State uncertainty where it is,** and say what we would test next.
- **Credit by name,** in the place a contribution is used: people, papers, data and images.
- **One idea a sentence.** Prefer a colon to a dash, and a full stop to either.

## Rules

1. One topic per session, one change at a time in an experiment.
2. Negative results are published like any other.
3. Every contribution is credited where it is used.
4. Nothing is counted for its own sake.
5. Everything is in the open, on GitHub.
