---
marp: true
theme: backpropagate
size: 16:9
paginate: true
math: mathjax
lang: en-GB
title: "Session 01: An Introduction to Neurosymbolics and Verification in AI Systems"
author: Prabakaran Chandran
style: |
  /* session-01.md only. Everything shared is in theme/backpropagate.css. */
  .lead.wide { max-width: none; }
  section.divider .side h1 { font-size: 62px; }
  .card .name { font: 600 28px/36px var(--block); letter-spacing: -.03em; color: var(--ink); }
  .rhythm .card { gap: 10px; }
  .rhythm .stat { font-size: 64px; line-height: 70px; }
  .picture-card { border-radius: var(--r); background: center / cover no-repeat; min-height: 100%; }
  .vlist { display: flex; flex-direction: column; gap: 8px; }
  .vlist > * { margin: 0; }
  .vrow { display: grid; grid-template-columns: 378px minmax(0, 1fr); column-gap: var(--gap); align-items: center; padding: 9px 24px; border-radius: var(--r); background: var(--card); }
  .vrow > * { margin: 0; }
  .vrow.hi { background: var(--butter); }
  .vrow .label { font-size: 24px; line-height: 30px; }
  .vrow .small { font-size: 22px; line-height: 30px; }
  .vrow .tag { font-size: 16px; line-height: 26px; padding: 0 12px; margin-left: 10px; vertical-align: 2px; }
  .band { height: 190px; min-height: 0; }
  .row6 { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: var(--gap); }
  .row6 .topic { padding: 22px 22px 24px; }
  .row6 .label { font-size: 23px; line-height: 29px; }
  .row6 .small { font-size: 21px; line-height: 29px; }
  .topics { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--gap); }
  .topics > .wide { grid-column: 1 / -1; }
  .topic { padding: 24px 28px 26px; border-radius: var(--r); background: var(--card); display: flex; flex-direction: column; gap: 8px; }
  .topic > * { margin: 0; }
  .topic.hi { background: var(--butter); }
  .topic .tag { align-self: flex-start; font-size: 18px; line-height: 32px; padding: 0 14px; }
  .why .card { gap: 12px; }
  .why .no { font: 700 64px/1 var(--block); letter-spacing: -.05em; color: var(--ink); }
  .ways .no { font: 700 48px/1 var(--block); letter-spacing: -.05em; color: var(--ink); }
  .fly { align-items: start; }
  .fly > img { width: 100%; height: auto; }
  .ways .card { gap: 6px; padding: 24px 32px 26px; }
  .ways .card > p.label { font-size: 30px; line-height: 38px; }
  .channels { display: grid; grid-template-columns: 280px 1fr; row-gap: 10px; column-gap: 32px; align-items: baseline; }
  .channels > * { margin: 0; }
  .channels .where { font: 600 28px/38px var(--sans); color: var(--ink); }
  /* From workshop.md, whose slides Sections 2 and 3 reuse */
  section .act { position: absolute; right: 128px; top: 64px; margin: 0; }   /* an activity, as a tag */
  .grow { gap: 32px; }
  .tight { gap: 10px; }
  .later { visibility: hidden; }        /* the first slide of a two-slide reveal */
  .say { font: 600 36px/48px var(--sans); color: var(--ink); }
  .quote { font: 600 46px/62px var(--block); letter-spacing: -.03em; color: var(--ink); max-width: 1600px; text-wrap: balance; }
  .quote.s { font-size: 38px; line-height: 52px; }
  .big.m { font-size: 88px; line-height: 96px; }
  .big.xl { font-size: 150px; line-height: 156px; }
  .mono { font: 600 40px/56px var(--mono); color: var(--ink); font-variant-ligatures: none; }
  .card.center { align-items: center; text-align: center; }
  .code-big pre { font-size: 38px; line-height: 58px; padding: 34px 42px; }
  .code-m pre { font-size: 27px; line-height: 40px; padding: 36px 44px; }
  .t30 table { font-size: 30px; line-height: 42px; }
  .refcols p { font-size: 24px; line-height: 33px; }
  .rowcard { display: grid; grid-template-columns: 420px 1fr; align-items: center; gap: 56px; padding: 30px 48px; }
  .rowcard > * { margin: 0; }
  .pairs { display: grid; grid-template-columns: 920px auto; gap: 16px 40px; align-items: center; justify-items: start; }
  .pairs > * { margin: 0; }
  .pairs .head { color: var(--quiet); font-size: 28px; line-height: 38px; }
  .pairs .s { width: 100%; padding: 20px 40px; border-radius: var(--r); background: var(--card); color: var(--ink); font-size: 34px; line-height: 46px; }
  .pairs .v { padding: 20px 36px; border-radius: var(--r); background: var(--butter); color: var(--on-art); font-size: 34px; line-height: 46px; font-weight: 650; white-space: nowrap; }
  .pairs .v.ok { background: none; padding-left: 4px; }
  .pairs.task { grid-template-columns: 760px 1fr; gap: 14px 40px; }
  .pairs.task .s { font-weight: 650; font-size: 30px; line-height: 42px; }
  .pairs.task .e { font-size: 30px; line-height: 42px; }
  .bars { gap: 22px; }
  .bars .what { width: 380px; flex: none; }
  .bars.w300 .what { width: 300px; }
  .bars.short .what { width: 170px; color: var(--ink); font-weight: 650; }
  .timeline { position: relative; display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: var(--gap); }
  .timeline::before { content: ""; position: absolute; left: 0; right: 0; top: 52px; height: 16px; border-radius: 99px; background: var(--card); }
  .timeline > div { display: flex; flex-direction: column; }
  .timeline > div > * { margin: 0; }
  .timeline .date { font-size: 24px; line-height: 32px; color: var(--quiet); font-weight: 600; }
  .timeline .dot { position: relative; width: 32px; height: 32px; margin: 12px 0 24px; background: var(--ink); }
  .timeline .card { flex: 1; padding: 24px 22px 28px; gap: 10px; }
  .timeline .card p { font-size: 24px; line-height: 33px; }
  .timeline .card p:first-child { font-size: 27px; line-height: 34px; font-weight: 650; color: var(--ink); }
  .card > p.stat { font-size: 56px; line-height: 64px; }
  .card > p.quote { font-size: 46px; line-height: 62px; }
  .card > p.say { font-size: 36px; line-height: 48px; }
  .card > p.mono { font-size: 40px; line-height: 56px; }
  .t24 table { font-size: 24px; line-height: 32px; }
  .t24 td { padding-top: 9px; padding-bottom: 9px; }
  .five .card { padding: 28px 26px 32px; gap: 8px; }
  .five .card p { font-size: 26px; line-height: 35px; }
  .five .card p:first-child { font-size: 30px; line-height: 38px; font-weight: 650; color: var(--ink); }
---

<!-- _class: cover -->
<!-- _paginate: false -->

<img class="picture" src="art/landscape.svg" alt="">

<div class="words">

### An Introduction to

# Neurosymbolics<br>and Verification<br>in AI Systems

</div>

<div class="plates">
<p class="plate"><img src="art/logo-wordmark.svg" alt="backpropagate.ai"></p>
<p class="plate">Prabakaran Chandran</p>
<p class="plate">Session 01, Sunday 20 December 2026</p>
</div>

<!--
Welcome everyone. This is the first session of backpropagate.ai.

The picture behind the title is a real loss landscape: a small network with 1,009 weights, trained from six starts. Each band is a range of loss. The same picture moves at the top of the site.
-->

---

<!-- _header: "Session 01" -->

## Today

<p class="lead">For anyone new to these ideas. The aim is a basic understanding, and a way to keep learning until it becomes working knowledge.</p>

<div class="steps roomy">
<div class="step"><p class="no">1</p><div><h3>backpropagate.ai</h3><p class="small quiet">Who we are, why we are building it, what we work on, and how to work with us</p></div><p class="mins">8 min</p></div>
<div class="step"><p class="no">2</p><div><h3>Neurosymbolics and verification: an introduction</h3><p class="small quiet">The words and ideas, from a program and a puzzle</p></div><p class="mins">14 min</p></div>
<div class="step"><p class="no">3</p><div><h3>Neurosymbolics and verification for agentic systems</h3><p class="small quiet">Why agents need checks, how to build them in, what goes wrong, and how to act on it</p></div><p class="mins">20 min</p></div>
<div class="step"><p class="no">4</p><div><h3>Experiments</h3><p class="small quiet">What we built and measured, and what runs next</p></div><p class="mins">10 min</p></div>
<div class="step"><p class="no">Q</p><div><h3>Questions</h3><p class="small quiet">From the room and the chat</p></div><p class="mins">8 min</p></div>
</div>
</div>

<!--
1 minute. Sixty minutes, in four parts. First the group. Then the two ideas from the ground up. Then the main part: checks in agentic systems and in practice. Then our experiments, and questions.

Say who this is for: no background in logic or formal methods is needed.
-->

---

<!-- _class: divider -->
<!-- _paginate: false -->

<img src="art/manifold.svg" alt="">

<div class="side">
<p class="part">01</p>

# backpropagate.ai

<p class="when">Section 1 · who we are, and why</p>

<div class="tags">
<p>How we see AI</p>
<p>What the group is</p>
<p>Why we are building it</p>
<p>An ecosystem of flywheels</p>
<p>Everyday learning</p>
<p>Two threads, open to more</p>
<p>How to work with us</p>
</div>
</div>

<!--
Section 1: the group. Eight slides, about eight minutes: how we see AI, who we are, why, how it works, what we focus on, and how to join.
-->

---

<!-- _header: "Section 1 · backpropagate.ai" -->

## AI as a medium for solving problems

<p class="lead wide">We do not study AI to keep up with trends, or only to prepare for the job market. We treat it as a medium: a new way to solve problems, including critical ones, and a more effective way to solve old ones.</p>

<div class="cols why">

<div class="card hi">

<p class="no">1</p>

### Problems first

We start from a problem that matters, and ask what AI makes possible: a new way to solve it, or a better one.

</div>

<div class="card">

<p class="no">2</p>

### Anyone, at a feasible scale

Everyone can take part with the time and compute they have. We choose questions that a laptop, a free notebook or a few cloud credits can answer.

</div>

<div class="card">

<p class="no">3</p>

### Open-ended

Our two threads are where we start, not a fence. New ideas, areas and threads are welcome: we want to see what is possible.

</div>

</div>

<!--
1.5 minutes. How we see AI, before anything else.

This group is not about following AI news, and it is not only about getting ready for the job market. We see AI as a medium: a new way to solve problems, including critical ones, and a more effective way to solve problems we already have.

Three things follow. We start from the problem. Anyone can take part, at a scale that works for them: a laptop, a free notebook, a few credits. And we keep it open-ended: the threads you will see in a minute are a starting point, not a limit.
-->

---

<!-- _header: "Section 1 · backpropagate.ai" -->

## An open ML research and working group

<p class="lead wide">We learn, work and solve problems together. Our research is applied: in many areas, across disciplines, and in the applications that come after.</p>

<div class="g12">
<div class="card s6">

### Applied, not only theory

We read the fundamental work and build on it: experiments, open-source tools and applications. We are not a lab for pure theory or for fundamental research alone.

</div>
<div class="card s3"><p class="name">Prabakaran Chandran</p><p class="small">Convenor · pracha.me</p></div>
<div class="card s3"><p class="name">Surya Ganesh</p><p class="small">Convenor · subygan.com</p></div>
<div class="card s6">

### Who it is for

Anyone who works on machine learning or is learning it, from any background. Sessions are free. A good question is enough to start.

</div>
<div class="card small s6">

### The team

The convenors set the dates and keep the group running. Other roles rotate: presenters and workshop leads, maintainers who keep a project running, scribes who write the notes, and everyone with questions and ideas.

</div>
</div>

<!--
1 minute. What the group is: an open ML research and working group. We learn together, work together and solve problems together.

Say clearly what kind of research this is. It is applied: we read the fundamental work and build on it, across disciplines and their applications. It is not pure theory.

Surya and I convene it. The other roles rotate, so the team is whoever takes part.
-->

---

<!-- _header: "Section 1 · backpropagate.ai" -->

## Why we are building it

<div class="cols why">

<div class="card">

<p class="no">1</p>

### End to end

Learning, research, applied research and building solutions, in one place. Each reinforces the others: building shows what we have not understood, and understanding improves what we build.

</div>

<div class="card hi">

<p class="no">2</p>

### The downstream of intelligence

Frontier research and scaling happen at well-funded labs. Downstream of them there is more work than any lab can do: applied research in niche disciplines, applications, their performance and safety, and wider adoption. A small open community can do real work there. We think this is where AI can create abundance.

</div>

<div class="card">

<p class="no">3</p>

### The joy of chasing gradients

Each session and workshop improves our understanding a little, brings in other perspectives, and leads to new ideas.

</div>

</div>

<!--
1.5 minutes. Three reasons.

First, end to end. Learning, research, applied research and building usually happen in different places. We put them together, because each one improves the others.

Second, what we call the downstream of intelligence. The largest models are trained at a few well-funded labs. Downstream of them there is far more to do: applied research in niche disciplines, applications, their performance and safety, and getting them adopted. A small open group can do real work there, at its own scale. We think this is where AI creates abundance.

Third, the joy of chasing gradients: the line on our site. We keep learning in small steps, and each session brings new perspectives and new ideas.
-->

---

<!-- _header: "Section 1 · backpropagate.ai" -->

## An ecosystem of flywheels

<div class="g12 fly">
<img class="s6" src="figures/session-01-flywheels.svg" alt="Three wheels, each turning: Learn (sessions and workshops), Build (project threads, applied research, open source) and Grow (people from any background, partners and patrons). Learning gives skills and questions to building; building gives visible outcomes to growth; growth brings people, credits and infrastructure back to learning">

<div class="stack at8 s5">

Each wheel turns the next. Learning gives people skills and questions to build. Building gives outcomes others can see. Outcomes bring more people, partners and patrons, and what we need to learn and build more.

<div class="card">

### Partners and patrons

Compute credits, infrastructure, or a real problem from your field. We are working towards these partnerships, so that more of this can run in the open.

</div>

<p class="quiet">Our part is to coordinate and to lead, so that the areas stay focused, the rhythm steady, and the outcomes visible to anyone.</p>

</div>

</div>

<!--
1 minute. This is how we think the group grows: not one loop, but three that drive each other.

Learn: sessions and workshops, learning together. Build: project threads, applied research, open source, working together. Grow: more people, from any background, and partners and patrons.

Follow the arrows. Learning gives people skills and questions. Building turns them into outcomes others can see. Visible outcomes bring people and support: credits, infrastructure, problems from other fields. And those make more learning and building possible.

We are at the start of this. Our part as convenors is to coordinate and to lead, so that the wheels keep turning: the areas stay focused, the rhythm steady, and the outcomes visible to anyone.
-->

---

<!-- _header: "Section 1 · backpropagate.ai" -->

## Everyday learning, not a ritual

<p class="lead wide">We work on the threads through learning sessions, workshops, projects, experiments and events. The work goes on between them, so that learning becomes part of what we do every day.</p>

<div class="cols rhythm">

<div class="card">
<p class="stat">1–2</p>
<p class="label">Sessions and workshops a month</p>
<p class="small">A session takes one topic from the foundations. A workshop is hands-on: we build and run something together.</p>
</div>

<div class="card">
<p class="stat">Always</p>
<p class="label">Projects and experiments</p>
<p class="small">Each thread keeps projects running, with small tasks anyone can pick up in any week.</p>
</div>

<div class="card">
<p class="stat">Both</p>
<p class="label">Events online and in person</p>
<p class="small">Online for everyone, and in person in each chapter.</p>
</div>

<div class="card hi">
<p class="stat">Yours</p>
<p class="label">Your everyday work</p>
<p class="small">Bring what you are learning or building to a thread. We help turn it into a note, an experiment or a project.</p>
</div>

</div>

<p class="quiet">Two threads to start: one goes deep into frontier models, the other spreads out from them. Both are open to new ideas. Everything is published, including what did not work.</p>

<!--
1 minute. This is not a community that meets once in a while for the sake of meeting. The threads are the centre, and we work on them in several ways: learning sessions and workshops, one or two a month; projects and experiments that keep running; and events, online and in person.

The last card matters most. Bring what you already learn or build to a thread, and we help you turn it into a note, an experiment or a project. That is how learning becomes everyday, and how one activity reinforces the next.

Two threads to start: one goes deep, one spreads out. Next slide.
-->

---

<!-- _header: "Section 1 · Thread 1 · going deep" -->

## Frontier Models and Sovereign AI

<p class="lead wide">Going deep into the models themselves: how capable models are built, trained, checked and run, and how a country, an organisation or a community can build and run its own.</p>

<div class="g12">
<div class="picture-card s3" style="background-image:url('art/residual-network.svg')"></div>
<div class="vlist at4 s9">
<div class="vrow"><p class="label">Foundation models and architectures</p><p class="small">The designs behind large models: transformers, and newer ones such as state-space models and mixtures of experts.</p></div>
<div class="vrow"><p class="label">Post-training and RL</p><p class="small">After pre-training: fine-tuning, and reinforcement learning from feedback or from checks.</p></div>
<div class="vrow"><p class="label">Small and specialized models</p><p class="small">Models that run on one GPU or a laptop, trained to do one kind of task well.</p></div>
<div class="vrow"><p class="label">Data and evaluations</p><p class="small">What models learn from, and how we measure what they can do.</p></div>
<div class="vrow hi"><p class="label">Neurosymbolics and verification<span class="tag">Today</span></p><p class="small">Learned models combined with logic and programs, and checks outside the model on what it produces.</p></div>
<div class="vrow"><p class="label">Agentic systems</p><p class="small">Models that act in steps: they plan, call tools, read the results and try again.</p></div>
<div class="vrow"><p class="label">Applications and sovereignty</p><p class="small">Putting capable models to work on our own data, compute and terms.</p></div>
<div class="vrow"><p class="label">Self-improvement</p><p class="small">Systems that improve from their own attempts: they generate, check, and learn from what passed.</p></div>
</div>
</div>

<!--
1 minute. The first thread goes deep: into the models themselves. How capable models are built, trained, checked and run, and how people outside the largest labs can build and run capable models of their own. That is what sovereign AI means here.

Read the list top to bottom: the architectures; post-training and reinforcement learning; small and specialized models; data and evaluations; neurosymbolics and verification, which is today; agents; applications and sovereignty; and last, self-improvement.
-->

---

<!-- _header: "Section 1 · Thread 2 · spreading out" -->

## AI Diffusion and Impact

<p class="lead wide">The downstream of intelligence: spreading out from the frontier, to see what is possible, and to bring AI to where it is needed.</p>

<div class="picture-card band" style="background-image:url('art/flow.svg')"></div>

<div class="row6">
<div class="topic"><p class="label">AI for science and discovery</p><p class="small">Models and search that help find and test new results in science and mathematics.</p></div>
<div class="topic"><p class="label">AI for the physical and living worlds</p><p class="small">Robots, sensors, climate, biology and health: AI that works with the world, not only with text.</p></div>
<div class="topic"><p class="label">Open-endedness</p><p class="small">Systems that keep producing new and interesting things without a fixed goal: where new ideas come from.</p></div>
<div class="topic"><p class="label">Downstream applications</p><p class="small">Applied work in critical domains such as legal, health care and defence, and in knowledge work.</p></div>
<div class="topic"><p class="label">Diffusion</p><p class="small">AI for low-resource and underrepresented communities: other languages, little compute, little data.</p></div>
<div class="topic hi"><p class="label">Your area</p><p class="small">The threads are open. Propose an area we have not listed, and we will look at it together.</p></div>
</div>

<!--
1 minute. The second thread spreads out. If the first goes deep into the frontier, this one asks what happens downstream of it: what becomes possible, and who it reaches.

Science and discovery. The physical and living worlds. Open-endedness, which is about where new ideas come from. Applications in critical domains such as legal, health care and defence, and in knowledge work. And diffusion: AI for communities with other languages, little compute or little data.

The last card is the point: these are starting points. Bring an area we have not listed.
-->

---

<!-- _header: "Section 1 · backpropagate.ai" -->

## How to work with us

<p class="lead wide">Small, steady steps with outcomes anyone can see. Every contribution is credited by name.</p>

<div class="cols ways">
<div class="card"><p class="no">1</p><p class="label">Learn</p><p class="small">Come to the sessions and workshops, and follow a thread over the months.</p></div>
<div class="card hi"><p class="no">2</p><p class="label">Build</p><p class="small">Join a project thread: take one task, run one experiment, or review one result.</p></div>
<div class="card"><p class="no">3</p><p class="label">Lead</p><p class="small">Present a topic, run a workshop, or maintain a project.</p></div>
<div class="card"><p class="no">4</p><p class="label">Support</p><p class="small">As a partner or patron: compute credits, infrastructure, or a real problem from your field.</p></div>
</div>

<div class="cols">

<div class="card small">

### Two chapters: United States and India

Sessions are timed for both: today at 8:30 pm ET on Sunday, and 7:00 am IST on Monday. Events are online and in person, and each has its own page on Luma.

</div>

<div class="card small">

### Where to find us

<div class="channels">
<p class="where">backpropagate.ai</p><p class="small">Sessions, threads, notes, experiments</p>
<p class="where">Luma</p><p class="small">Every event, and registration</p>
<p class="where">GitHub</p><p class="small">github.com/backpropagate-ai: ideas, code, notes</p>
</div>

</div>

</div>

<!--
0.5 minutes. Four ways to work with us, from the lightest to the most involved. Learn: come to sessions and workshops. Build: join a project thread and take one small task. Lead: present, run a workshop or maintain a project. Support: as a partner or patron.

What makes it work is consistency: small steps, a steady rhythm, and something visible at the end of each: a note, code or a result. Every contribution is credited by name.

We are one group with two chapters, in the US and India. Thank you to everyone who got up early in India. Everything is on the site, on Luma and on GitHub.

That is the group. Now the topic.
-->

---

<!-- _class: divider -->
<!-- _paginate: false -->

<img src="art/gaussian-process.svg" alt="">

<div class="side">
<p class="part">02</p>

# Neurosymbolics and verification

<p class="when">Section 2 · 14 minutes</p>

<div class="tags">
<p>A program that passed 100 tests</p>
<p>What “right” means</p>
<p>Generator, specification, verifier</p>
<p>Kinds of checks</p>
<p>What neurosymbolic means</p>
<p>A puzzle, split in two</p>
<p>What symbols add and cost</p>
</div>
</div>

<!--
Section 2: the two ideas from the ground up, for people new to them.
-->

---

<!-- _header: "Section 2 · outline for review" -->

## Section 2: what it will cover

<p class="lead wide">Foundations for beginners: the words and ideas that the rest of the session uses. Draft: the slides are to be written.</p>

<div class="small">

|  | Slide | What it shows | Built from |
|---|---|---|---|
| 1 | A program that passed 100 tests | same_sign: 441 pairs, and 100 random tests missed the one that fails | Experiment 01 |
| 2 | What “right” means | A specification, through the sorted-list exercise | Workshop deck |
| 3 | Generator, specification, verifier | The three words, and what sound and complete mean | Workshop deck |
| 4 | Kinds of checks | Tests, solvers, proof checkers, learned judges and people: what an acceptance shows | Lecture deck |
| 5 | What neurosymbolic means | A learned model with logic, programs or causal graphs, and where the symbols come from | Lecture deck |
| 6 | A puzzle, split in two | The network translates the sentences; the solver reasons | Workshop deck |
| 7 | What symbols add and cost | Exact steps and hard limits, against translation and computation | Workshop deck |

</div>

<!--
Draft outline for review: seven slides, about two minutes each. Nothing here is final.
-->

---

<!-- _class: divider -->
<!-- _paginate: false -->

<img src="art/density.svg" alt="">

<div class="side">
<p class="part">03</p>

# Neurosymbolics and verification for agentic systems

<p class="when">Section 3 · 20 minutes</p>

<div class="tags">
<p>An agent is a model in a loop</p>
<p>More tries need a check</p>
<p>Where a check goes</p>
<p>Checks in practice</p>
<p>When the check is weak</p>
<p>Five questions for your own agent</p>
<p>One task in five lines</p>
</div>
</div>

<!--
Section 3: the main part. Foundations, practical insight, and what you can do with it.
-->

---

<!-- _header: "Section 3 · outline for review" -->

## Section 3: what it will cover

<p class="lead wide">Why agents need checks, how they are built in, what goes wrong, and how to act on it. Draft: the slides are to be written.</p>

<div class="small">

|  | Slide | What it shows | Built from |
|---|---|---|---|
| Why | An agent is a model in a loop | Errors add up over steps, $p^n$; a check after each step stops them | New |
| Why | More tries need a check | Coverage against selection: 16% to 56% of issues, with tests to pick | Brown et al. (2024) |
| How | Where a check goes | Around the model: translate, check, feed back, search, guard. Inside it: filter, reward | Our lab’s reading list |
| How | Checks in practice | Coding agents and their tests, tools that call a solver, search scored by a verifier | Lecture deck |
| What | When the check is weak | Gamed hidden tests, wrong specifications, right answers from wrong symbols | Workshop deck |
| Act | Five questions for your own agent | What right means, what checks it, what it misses, what the agent sees, what to measure | New |
| Act | One task in five lines | Each person writes a check for something in their own work | Workshop deck |

</div>

<!--
Draft outline for review: seven slides, about three minutes each. Nothing here is final.
-->

---

<!-- _class: divider -->
<!-- _paginate: false -->

<img src="art/landscape.svg" alt="">

<div class="side">
<p class="part">04</p>

# Experiments

<p class="when">Section 4 · 10 minutes</p>

<div class="tags">
<p>What we ran</p>
<p>What runs next</p>
<p>Where it runs</p>
<p>How to join one</p>
</div>
</div>

<!--
Section 4: our own experiments. The ones we have run, and the ones we will run next on cloud machines.
-->

---

<!-- _header: "Section 4 · outline for review" -->

## Experiments: what we ran, and what runs next

<p class="lead wide">Each is one question, a baseline that reproduces, and one change. The next ones run on cloud machines (RunPod or Hugging Face Jobs). Draft.</p>

<div class="small">

| Experiment | Question | Read first | Status |
|---|---|---|---|
| 01 Tests or proof | How often is an answer that passed tests still wrong? | Chen et al. (2021) | Run: 560 programs |
| 02 Symbols for a small model | Does a solver help a 1.5B model with ordering puzzles? | Pan et al. (2023), Logic-LM | Run: 240 puzzles |
| 03 A cheap verifier | How often is a sampled check fooled, and does a search find it? | Romera-Paredes et al. (2023) | Run: cap sets |
| Next: repair | Does the breaking input help a model fix its answer, with the same number of attempts? | Baldur; DafnyBench | To design |
| Next: specifications | When a model writes the specification, how often does it run but mean something else? | Yang et al. (2024) | To design |
| Next: the filter | Does fine-tuning on proved answers beat fine-tuning on tested ones? | DeepSeek-Prover | To design |

</div>

<!--
Draft outline for review. The first three have results; the next three are the next rungs of our lab’s plan, to design and run on cloud machines. Which run first, and on which models, is still to decide.
-->
