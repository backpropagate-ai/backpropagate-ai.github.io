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
  .sym .topic { gap: 10px; }
  .sym .snip { margin-top: auto; padding: 10px 18px; border-radius: 14px; background: var(--bg); font: 500 20px/30px var(--mono); color: var(--ink); font-variant-ligatures: none; white-space: pre-wrap; }
  .ways4 .card { padding: 26px 30px 30px; gap: 10px; }
  .practice .card > p { font-size: 26px; line-height: 37px; }
  .lean pre { font-size: 30px; line-height: 46px; padding: 34px 40px; }
  .lean ol { gap: 18px; }
  .lean ol > li { font-size: 27px; line-height: 38px; }
  .lean ol > li::before { line-height: 38px; }
  .lean + .stack .card { gap: 12px; }
  section > * + p.fig { margin-top: 32px; }
  section > p.fig + * { margin-top: 32px; }
  /* The one line the presenter reads aloud: at the foot of the content, wherever the slide leaves room */
  .anchor { margin-top: auto !important; padding-top: 24px; display: flex; align-items: baseline; gap: 18px; font: 600 30px/42px var(--sans); color: var(--ink); }
  .anchor::before { content: ""; flex: none; width: 32px; height: 6px; border-radius: 99px; background: var(--ink); transform: translateY(-9px); }
---

<!-- _class: cover -->
<!-- _paginate: skip -->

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

---

<!-- _header: "Session 01" -->

## Tonight’s question: how do we know when to trust what AI produces?

<p class="lead wide">AI can now produce answers, code and actions at enormous scale. How do we know when to trust them, and what does it take to build systems we can trust?</p>

<div class="steps roomy">
<div class="step"><p class="no">1</p><div><h3>backpropagate.ai</h3><p class="small quiet">Who we are, and why we are building a community around problems like this one</p></div></div>
<div class="step"><p class="no">2</p><div><h3>Foundations: where exact knowledge lives, and how to check</h3><p class="small quiet">Two ways to compute, how they combine, and what a check can and cannot guarantee</p></div></div>
<div class="step"><p class="no">3</p><div><h3>Agentic systems: checks between steps, and checks that train</h3><p class="small quiet">What changes when a model acts many times in a row, how checks are built in, and where they stop helping</p></div></div>
<div class="step hi"><p class="no">4</p><div><h3>Where to begin, and your questions</h3><p class="small quiet">Start from wherever you are. No background in logic or formal methods is needed.</p></div></div>
</div>

---

<!-- _class: divider -->
<!-- _paginate: skip -->

<img src="art/manifold.svg" alt="">

<div class="side">
<p class="part">01</p>

# backpropagate.ai

<p class="when">Section 1 · who we are, and why a community</p>

<div class="tags">
<p>How we see AI</p>
<p>What the group is</p>
<p>Why we are building it</p>
<p>An ecosystem of flywheels</p>
<p>Thinking, doing and learning</p>
<p>Two threads, open to more</p>
<p>How to work with us</p>
</div>
</div>

---

<!-- _header: "Section 1 · backpropagate.ai" -->

## AI as an accelerated medium for solving problems, discovery and abundance

<p class="lead wide">backpropagate.ai is a place for research at every scale, where fundamental research meets applications. We try to understand things from first principles, and to do useful, impactful work at any level, exploring what is possible from fundamental research to its applications and their diffusion.</p>

<div class="cols ways">
<div class="card"><p class="no">1</p><p class="label">Fundamental research</p><p class="small">Understanding how and why things work, from first principles.</p></div>
<div class="card"><p class="no">2</p><p class="label">Applied research</p><p class="small">Bringing that understanding to problems in specific fields.</p></div>
<div class="card"><p class="no">3</p><p class="label">Impactful applications</p><p class="small">Building things people use, including in critical domains.</p></div>
<div class="card hi"><p class="no">4</p><p class="label">Diffusion</p><p class="small">Bringing the benefits to more people, at a scale a laptop can reach.</p></div>
</div>

<p class="quiet">We see AI as a medium through which old problems can be solved sooner, new results found faster, and capability shared more widely.</p>

<p class="anchor">Useful, impactful work is possible at every level, from first principles to diffusion.</p>

---

<!-- _header: "Section 1 · backpropagate.ai" -->

## A free, open-source working group for the machine-learning community

<p class="lead wide">backpropagate.ai is a free, open-source, pro bono ecosystem working group. We learn, build and solve problems together, and try to set good learning standards as we go.</p>

<div class="g12">
<div class="card s6">

### Applied, not only theory

We read the fundamental work and build on it: experiments, open-source tools and applications, across disciplines.

</div>
<div class="card s3"><p class="name">Prabakaran Chandran</p><p class="small">Co-host · pracha.me</p></div>
<div class="card s3"><p class="name">Surya Ganesh</p><p class="small">Co-host · subygan.com</p></div>
<div class="card s6">

### Who it is for

Anyone who works on machine learning or is learning it, from any background. Sessions are free. A good question is enough to start.

</div>
<div class="card small s6">

### The team

The co-leads take ownership of execution: enabling people, coordinating the threads and keeping the rhythm. We are just getting started and improve continuously. Presenters, workshop leads, maintainers and scribes rotate; the ecosystem is open.

</div>
</div>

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

Frontier research and scaling happen at well-funded labs. Downstream of them there is more work than any lab can do: applied research in niche disciplines, applications, their performance and safety, and wider adoption. That is where we think a small open group can add the most.

</div>

<div class="card">

<p class="no">3</p>

### The joy of chasing gradients

Each session adds one small step, and usually one new question.

</div>

</div>

<p class="anchor">There is more work downstream of the frontier labs than they can do.</p>

---

<!-- _header: "Section 1 · backpropagate.ai" -->

## Three flywheels: learn, build and grow

<div class="g12 fly">
<img class="s6" src="figures/session-01-flywheels.svg" alt="Three wheels, each turning: Learn (sessions and workshops), Build (project threads, applied research, open source) and Grow (people from any background, partners and patrons). Learning gives skills and questions to building; building gives visible outcomes to growth; growth brings people, credits and infrastructure back to learning">

<div class="stack at8 s5">

<div class="card">
<p class="label">Learn turns Build</p>
<p class="small">Sessions and workshops give people the skills and the questions to build with.</p>
</div>

<div class="card">
<p class="label">Build turns Grow</p>
<p class="small">Projects and open source give outcomes that anyone can see and use.</p>
</div>

<div class="card hi">
<p class="label">Grow turns Learn</p>
<p class="small">Outcomes bring people, partners and patrons: compute credits, infrastructure and real problems. We are working towards these partnerships.</p>
</div>

</div>

</div>

---

<!-- _header: "Section 1 · backpropagate.ai" -->

## Thinking, doing and learning, and making things together

<p class="lead wide">Each thread holds three kinds of work, so there is room for research at every scale. Underneath them is how we learn: first-principles thinking, paper reading and book discussions, sessions and workshops.</p>

<div class="cols ways">
<div class="card"><p class="no">1</p><p class="label">Fundamental research</p><p class="small">New algorithms, methods and possibilities, and understanding why things work, from first principles.</p></div>
<div class="card"><p class="no">2</p><p class="label">Applied research</p><p class="small">Taking those ideas to real problems and domains, learning what works and what does not, and measuring it honestly.</p></div>
<div class="card"><p class="no">3</p><p class="label">Building and diffusion</p><p class="small">Turning them into useful, impactful applications that others can use.</p></div>
<div class="card hi"><p class="no">+</p><p class="label">Learning continuously</p><p class="small">We read papers and discuss books together, review each session and improve the next. Bring what you are already learning or building.</p></div>
</div>

<p class="quiet">Two threads to start: Frontier Models goes deep into the models, and AI Diffusion spreads out from them. Both have room for all three kinds of work, and both are open to new ideas.</p>

<p class="anchor">An ecosystem that grows by thinking, doing and learning, and making things together.</p>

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

---

<!-- _header: "Section 1 · backpropagate.ai" -->

## How to work with us

<p class="lead wide">Small, steady steps with outcomes anyone can see. Every contribution is credited by name.</p>

<div class="cols ways">
<div class="card"><p class="no">1</p><p class="label">Learn</p><p class="small">Come to the sessions and workshops, and follow a thread over the months.</p></div>
<div class="card hi"><p class="no">2</p><p class="label">Build</p><p class="small">Join a thread, in research or in building: take one task, run one experiment, or review one result.</p></div>
<div class="card"><p class="no">3</p><p class="label">Lead</p><p class="small">Present a topic, run a workshop, or maintain a project.</p></div>
<div class="card"><p class="no">4</p><p class="label">Support</p><p class="small">As a partner or patron: compute credits, infrastructure, or a real problem from your field.</p></div>
</div>

<div class="cols">

<div class="card small">

### Chapters, open to anyone

United States: the Northeast (New York and New Haven) and the West (San Francisco Bay Area). India: Bangalore, and potentially anywhere in India. Online sessions are open to anyone, anywhere.

</div>

<div class="card small">

### Where to find us

<div class="channels">
<p class="where">backpropagate.ai</p><p class="small">Sessions, threads, notes, experiments</p>
<p class="where">Slack</p><p class="small"><a href="https://app.slack.com/t/backpropagate/join/HsKJ5Wqb9SH">Join the backpropagate workspace</a></p>
<p class="where">Luma</p><p class="small">Every event, and registration</p>
<p class="where">GitHub</p><p class="small">github.com/backpropagate-ai: code and notes will be shared here</p>
</div>

</div>

</div>

---

<!-- _class: divider -->
<!-- _paginate: skip -->

<img src="art/gaussian-process.svg" alt="">

<div class="side">
<p class="part">02</p>

# Neurosymbolics and verification

<p class="when">Section 2 · foundations</p>

<div class="tags">
<p>A question we have all felt</p>
<p>The mental map</p>
<p>Two ways to compute</p>
<p>What counts as a symbol</p>
<p>Four ways they combine</p>
<p>In practice</p>
<p>Anatomy of a check</p>
<p>Tests and proofs</p>
<p>Where formal verification comes in</p>
<p>What Lean checks</p>
</div>
</div>

---

<!-- _header: "Section 2 · Foundations" -->

## A question we have all felt: when can we trust a fluent answer?

<div class="topics">
<div class="topic"><p class="label">Why is a fluent answer sometimes wrong?</p><p class="small">A model predicts what is likely, not what is true. Usually that is enough; on an unusual case it can be confidently wrong.</p></div>
<div class="topic"><p class="label">Why can’t the model just check itself?</p><p class="small">A check made by the same model shares its blind spots. A useful check sits outside the model.</p></div>
<div class="topic hi"><p class="label">What would it take to be sure?</p><p class="small">Write down what “right” means, and let something exact check it: a test, a solver, a proof checker.</p></div>
</div>

<div class="cols">
<div class="card small"><p class="label">Where should exact knowledge live?</p><p>Neurosymbolics: learned models for messy input, written-out rules for exact steps.</p></div>
<div class="card small"><p class="label">How do we check without trusting the model?</p><p>Verification: a specification, a candidate, and a checker outside the model.</p></div>
<div class="card small"><p class="label">How strong can a check be?</p><p>From review and tests, which give evidence, to solvers and proofs, which cover every case.</p></div>
</div>

<p class="anchor">Two ideas answer these questions: put exact knowledge where it belongs, and check outside the model.</p>

---

<!-- _header: "Section 2 · Foundations" -->
<!-- _footer: "Our synthesis, after Kambhampati et al. (2024) [R8]; Kautz (2022) [R6]; de Moura (2026) [R18]." -->

## The mental map: a model proposes, a specification defines right, a checker decides

<p class="fig"><img src="figures/session-01-mental-map.svg" alt="Blue is learned, green is written out. 1, who proposes: a learned model, flexible and approximate, fed by written-out knowledge: facts, tools and rules on its output. It sends a candidate to 3, who checks, and how strongly: a checker outside the model, from tests to solvers to proof checkers. The checker reads 2, what counts as right: a specification, written out, the hard part. On pass, the candidate is accepted. Otherwise errors are fed back to the model, and verdicts can train it"></p>

<div class="cols small">
<p><b>Neurosymbolic:</b> written-out knowledge in the loop: facts the model reads, tools it calls, rules on its output, rewards in training.</p>
<p><b>Verification:</b> a checker outside the model compares the candidate with the specification. Tests give evidence; proofs give a guarantee within the specification.</p>
</div>

<p class="anchor">Three questions for any AI system: who proposes, what counts as right, and who checks.</p>

---

<!-- _header: "Section 2 · Foundations" -->

## Two ways to compute: learning patterns and executing rules

<p class="lead wide">Two ways a computer can reach an answer, each strong where the other is weak.</p>

<p class="fig"><img src="figures/session-01-two-modes.svg" alt="Left, neural: a handwritten 7 and a sound wave go into a small network, which answers “7” with probability 0.93. Right, symbolic: structured facts, income 84000 and status single, go through an explicit rule, if income is over 50000 the rate is 0.22, and the answer is exactly 18,480.00"></p>

<div class="cols">

<div class="card">

### Neural: learned patterns

Continuous weights, learned from examples. Strong on noisy, ambiguous input: handwriting, speech, messy text. Approximate and probabilistic, and can be confidently wrong on unusual cases.

</div>

<div class="card">

### Symbolic: explicit rules

Rules, schemas and logic, written down. Strong on exact multi-step deduction and on policy: tax, access control. Exact, auditable, repeatable; brittle on raw input.

</div>

</div>

<p class="anchor">Models are good at messy input; rules are good at exact answers. Use each where it is strong.</p>

---

<!-- _header: "Section 2 · Foundations" -->

## What counts as a symbol in modern AI

<p class="lead wide">Not only 1980s expert systems: symbols are already in most software you use.</p>

<div class="topics sym">
<div class="topic"><p class="label">Schemas and types</p><p class="small">Fixes the shape of the data: the right fields, with the right types.</p><p class="snip">{"amount": 42.50, "currency": "USD"}</p></div>
<div class="topic"><p class="label">Programs and queries</p><p class="small">Runs the same way every time: same query, same answer.</p><p class="snip">SELECT sum(amount) FROM ledger<br>WHERE settled</p></div>
<div class="topic"><p class="label">Ontologies and knowledge graphs</p><p class="small">Shared entities and relations: FIBO in finance, SNOMED CT in medicine.</p><p class="snip">Loan --hasBorrower--> LegalEntity</p></div>
<div class="topic"><p class="label">Search trees and plans</p><p class="small">Legal states and moves: game trees, planners (PDDL), syntax trees.</p><p class="snip">state → action → next_state</p></div>
<div class="topic"><p class="label">Constraint and policy solvers</p><p class="small">SAT and SMT solvers such as Z3: is there any input that makes these constraints true?</p><p class="snip">x + y = 10, x > 0</p></div>
<div class="topic"><p class="label">Formal logic and proof assistants</p><p class="small">Statements and proofs that a small kernel checks, such as Lean.</p><p class="snip">theorem add_comm (a b : Nat) :<br>  a + b = b + a</p></div>
</div>

<p class="anchor">Symbols are already everywhere in your stack. The question is how the model connects to them.</p>

---

<!-- _header: "Section 2 · Foundations" -->
<!-- _footer: "Adapted from Kautz (2022) [R6]: his types 3 and 6, 2, and 4 and 5. Constrained decoding is newer." -->

## Four ways neural and symbolic systems combine

<p class="fig"><img src="figures/session-01-four-ways.svg" alt="Four schematics. One: a question goes to a model, which writes code for a solver, which gives the exact answer. Two: a model scores the branches of a symbolic search tree, and one path is followed. Three: a schema masks the model's next token, so only 42.50 is allowed and “hello” and a closing brace are struck out. Four: a model's output goes to rules, which send a loss or reward back to the model"></p>

<div class="cols ways4">
<div class="card"><p class="label">Translate, then solve</p><p class="small">A model parses language into code, SQL or constraints; a solver computes the exact result.</p><p class="small quiet">PAL, Logic-LM</p></div>
<div class="card"><p class="label">Neural-guided search</p><p class="small">Symbolic search explores the legal states; a neural model scores the promising branches.</p><p class="small quiet">AlphaGo, AlphaGeometry</p></div>
<div class="card"><p class="label">Constrained decoding</p><p class="small">A grammar, schema or type checker masks invalid tokens during generation.</p><p class="small quiet">Structured outputs (JSON mode)</p></div>
<div class="card hi"><p class="label">Symbolic training signal</p><p class="small">Rules or verifiers compute a loss or reward that updates the model’s weights.</p><p class="small quiet">DeepProbLog, Semantic Loss, RLVR</p></div>
</div>

<p class="anchor">Four ways to connect them: hand off, search, constrain, or train.</p>

---

<!-- _header: "Section 2 · Foundations" -->
<!-- _footer: "Towell & Shavlik (1994); Richardson & Domingos (2006); Manhaeve et al. (2018) [R10]; Trinh et al. (2024) [R12]." -->

## Across model generations: the line between learned and written keeps moving

<div class="timeline">
<div><p class="date">1994</p><p class="dot"></p><div class="card"><p>Classic neural networks</p><p>KBANN compiles domain rules into a network’s initial weights.</p></div></div>
<div><p class="date">2006–18</p><p class="dot"></p><div class="card"><p>Probabilistic logic</p><p>Markov logic and ProbLog attach probabilities to rules; DeepProbLog then trains neural perception through them.</p></div></div>
<div><p class="date">2016–19</p><p class="dot"></p><div class="card"><p>Vision: questions about images</p><p>Neural Module Networks and NS-CL turn a question into a small program that runs over the objects in an image.</p></div></div>
<div><p class="date">2022–23</p><p class="dot"></p><div class="card"><p>LLMs and interpreters</p><p>PAL and Logic-LM hand arithmetic and deduction to Python and symbolic solvers.</p></div></div>
<div><p class="date">2024</p><p class="dot"></p><div class="card"><p>Olympiad deduction</p><p>AlphaGeometry: a language model suggests constructions; a symbolic engine does the deduction.</p></div></div>
<div><p class="date">2025–26</p><p class="dot"></p><div class="card"><p>Agentic stacks</p><p>Code sandboxes, knowledge graphs for retrieval, policy solvers and Lean provers.</p></div></div>
</div>

<p class="anchor">The line between what is learned and what is written down keeps moving towards learning; it has not disappeared.</p>

---

<!-- _header: "Section 2 · Foundations" -->
<!-- _footer: "Backes et al. (2018), Zelkova [R20]; Cutler et al. (2024), Cedar [R21]; EDM Council, FIBO [R49]; SNOMED International." -->

<style scoped>
.lx { display: grid; grid-template-columns: 330px minmax(0, 1fr) 48px minmax(0, 1fr); gap: 18px 24px; align-items: stretch; margin-top: 40px; }
.lx > * { margin: 0; }
.lx .hd { font: 600 24px/32px var(--sans); color: var(--quiet); }
.lx .dom { font: 650 30px/40px var(--sans); color: var(--ink); align-self: center; }
.lx .lrn, .lx .ex { padding: 22px 30px; border-radius: var(--r); font-size: 27px; line-height: 37px; color: var(--on-art); }
.lx .lrn { background: #c6e3f7; }
.lx .ex { background: #ddefb4; }
.lx .arr { align-self: center; text-align: center; font: 700 40px/1 var(--sans); color: var(--ink); }
</style>

## In practice, a model reads the messy input and a rule enforces the exact limit

<div class="lx">
<p></p><p class="hd">Learned: the model reads</p><p></p><p class="hd">Written out: a rule or solver decides</p>
<p class="dom">Finance and risk</p><p class="lrn">Scores credit risk; in the US, for example, a decline must come with specific reasons</p><p class="arr">→</p><p class="ex">Rule engines enforce hard regulatory limits; FIBO is a shared vocabulary</p>
<p class="dom">Cloud security</p><p class="lrn">Answers questions about permissions in plain language</p><p class="arr">→</p><p class="ex">A solver checks whether any request can reach a resource</p>
<p class="dom">Health records</p><p class="lrn">Maps clinical notes onto standard codes</p><p class="arr">→</p><p class="ex">SNOMED CT fixes what each code means</p>
<p class="dom">Analytics</p><p class="lrn">Writes a query for “revenue by region”</p><p class="arr">→</p><p class="ex">A semantic layer defines revenue once, in SQL</p>
</div>

<p class="anchor">The model handles the messy input; the written-out part handles what must be exact.</p>

---

<!-- _header: "Section 2 · Foundations" -->
<!-- _footer: "Hoare (1969) [R3]; Kambhampati et al. (2024) [R8]; de Moura & Bjørner (2008) [R14]." -->

## Anatomy of a check: a specification, a candidate and a checker

<p class="fig"><img src="figures/session-01-verifier-triad.svg" alt="A specification, what right means, and a candidate, code, a plan or a proof, both go into an independent checker outside the model that made the candidate. On pass, the candidate is accepted: it meets the specification. On fail, the checker returns a counterexample: an input that breaks it"></p>

<div class="cols">
<div class="card small"><p class="label">Specification</p><p>What “right” means, written precisely enough for a program to check. The hard part.</p></div>
<div class="card small hi"><p class="label">Sound</p><p>A sound checker never accepts something that breaks the specification. If it says yes, you can rely on it.</p></div>
<div class="card small"><p class="label">Complete</p><p>A complete checker never rejects something that meets it. Many useful checkers are sound but may answer “unknown”.</p></div>
</div>

<p class="anchor">A check is only as strong as its specification, and only as trustworthy as its checker.</p>

---

<!-- _header: "Section 2 · Foundations" -->

## The ladder of evidence: tests sample inputs, proofs cover them all

<p class="fig"><img src="figures/session-01-spectrum.svg" alt="Left: a grid of possible inputs. Testing tries 11 of them, and the bug sits between them. Proof covers every input the specification allows. Right: a ladder of checks, from human review and LLM judges to test suites, types and schemas, and solvers and proof checkers, going from evidence to a guarantee within the specification"></p>

<div class="cols">

<div class="card small">

### Empirical checks give evidence

People, LLM judges and test suites look at some cases. A pass tells you nothing certain about the inputs nobody tried.

</div>

<div class="card small hi">

### Formal checks give a guarantee

Proof checkers and solvers are built to be sound: if they accept, the property holds for every input the specification allows, unless the checker itself has a bug.

</div>

</div>

<p class="anchor">Tests look at some inputs; a proof covers every input the specification allows.</p>

---

<!-- _header: "Section 2 · Foundations" -->
<!-- _footer: "Prime Intellect, verifiers docs [R47]; Hugging Face TRL [R43]; AWS, Automated Reasoning checks [R22]." -->

<style scoped>
.vlist { gap: 12px; }
.vrow { padding: 14px 24px; }
.vrow .small { font-size: 24px; line-height: 33px; }
.vrow .tag { display: table; margin: 6px 0 0; }
</style>

## Verification means several things

<p class="lead wide">Six things people call verification, from the strongest guarantee down.</p>

<div class="vlist">
<div class="vrow hi"><p class="label">Formal verification<span class="tag">Lean · Z3 · NuSMV</span></p><p class="small">Checks a property for every input or state in scope. Guarantees it, if the checker is sound. Misses what the specification leaves out, and any gap between the model and the real system.</p></div>
<div class="vrow"><p class="label">Execution checks<span class="tag">tests · compilers · types</span></p><p class="small">Checks that it builds, has the right shape, and passes the cases written. Guarantees structure and those cases. Misses the inputs nobody tried, and values that are well-typed but wrong.</p></div>
<div class="vrow"><p class="label">RL environments<span class="tag">verifiers · TRL</span></p><p class="small">Scores each attempt with a rubric: a weighted sum of reward functions, which can be code checks or LLM judges. A training signal, as strong as its weakest function. Can be gamed.</p></div>
<div class="vrow"><p class="label">Semantic checks<span class="tag">judges · grounding</span></p><p class="small">An LLM judges whether an answer follows a rubric, is supported by its sources, cites correctly. Scales a second opinion. No guarantee: it can share the model’s blind spots.</p></div>
<div class="vrow"><p class="label">Evals<span class="tag">a set and a score</span></p><p class="small">Measures how often a system succeeds over a fixed set of cases. Gives a rate on that set. Misses cases unlike the set, and says nothing certain about the next answer.</p></div>
<div class="vrow"><p class="label">Human review<span class="tag">experts · sign-off</span></p><p class="small">Checks intent, context and what nobody wrote down. Gives judgement and accountability. Cannot enumerate every scenario; slow, and varies between reviewers.</p></div>
</div>

<p class="anchor">Ask of any “verified” claim: checked against what, by what, and for which inputs?</p>

---

<!-- _header: "Section 2 · Foundations" -->
<!-- _footer: "Marques-Silva & Sakallah (1999); de Moura & Bjørner (2008) [R14]; de Moura & Ullrich (2021) [R16]; Klein et al. (2009) [R19]." -->

<style scoped>
.fig { justify-content: flex-start; }
</style>

## Where formal verification comes in: a solver searches, a small checker confirms

<p class="fig"><img src="figures/session-01-add-inside.svg" alt="Two rows. Inside a solver: constraints, the problem written as clauses over variables, go into search, which decides a value, propagates what follows, and on a conflict learns a clause and backs up. It ends in one of two answers: sat, with a model, a concrete solution or counterexample; or unsat, no solution exists, and a proof can be emitted. Inside Lean: a statement, the claim written as a type, in green; tactics, proof steps from a person or an AI, in blue; the elaborator fills in the details and builds a proof term, in green; the kernel, small, type-checks the whole term, in green; accepted: the term has the statement's type"></p>

<div class="cols">

<div class="card small">

### Searching is hard; checking is small

A solver may search for a long time, but its answer is easy to check: plug the model in, or re-check the unsat proof. Lean’s kernel only checks; it never searches.

</div>

<div class="card small hi">

### Where it is worth the cost today

Chips, flight-control code, operating-system kernels and cloud access policies: places where a failure costs more than the proof.

</div>

</div>

<p class="anchor">Anyone may search for the answer. A small, trusted program checks it.</p>

---

<!-- _header: "Section 2 · Foundations" -->
<!-- _footer: "de Moura & Ullrich (2021), Lean 4 [R16]; de Moura (2026), talk slides [R18]; Yang et al. (2024) [R5]." -->

## What “verified in Lean” guarantees, and what it does not

<div class="g12">
<div class="stack s6 lean">

```lean
theorem clamp_nonneg (x : Int) :
    0 ≤ max 0 x := by
  omega
```

1. **Formal statement.** The first two lines: the claim, in Lean’s language.
2. **Tactic proof.** `omega`, a decision procedure for linear integer arithmetic, finds the proof.
3. **A small kernel.** It re-checks every inference step. You trust the kernel and the axioms, not the tactic or the model that wrote the proof.

</div>
<div class="stack at7 s6">
<div class="card">
<h3>Guaranteed: proof validity</h3>
<p>Every step follows from the axioms and definitions, and nothing is left unproved (no <code>sorry</code>). If an AI model proposes many bad proofs, the kernel rejects every one.</p>
</div>
<div class="card hi">
<h3>Not guaranteed: specification faithfulness</h3>
<p>Whether the formal statement says what you meant in plain English. Formalize the wrong assumption, and Lean proves the wrong claim with certainty.</p>
</div>
</div>
</div>

<p class="anchor">Lean tells you the proof is valid. It cannot tell you the statement is what you meant.</p>

---

<!-- _class: divider -->
<!-- _paginate: skip -->

<img src="art/density.svg" alt="">

<div class="side">
<p class="part">03</p>

# Neurosymbolics and verification for agentic systems

<p class="when">Section 3 · agentic systems</p>

<div class="tags">
<p>Why checks between steps</p>
<p>Where checks sit</p>
<p>Three patterns</p>
<p>Checks that train models</p>
<p>Models with exact checkers</p>
<p>From documents to checks</p>
<p>Two case studies</p>
<p>Where it breaks</p>
<p>What scale may change</p>
</div>
</div>

---

<!-- _header: "Section 3 · Agentic systems" -->
<!-- _footer: "Illustration only: it assumes each step is right independently, with the same probability p." -->

<style scoped>
.sss { justify-content: center; gap: 20px; }
.sss p { font-size: 28px; line-height: 40px; }
.pn { justify-content: center; gap: 18px; }
.pn .row { display: grid; grid-template-columns: 130px minmax(0, 1fr) 90px; gap: 18px; align-items: center; }
.pn .row > * { margin: 0; }
.pn .n { font: 600 26px/34px var(--sans); color: var(--ink); }
.pn .bar { height: 44px; border-radius: 12px; background: #c6e3f7; }
.pn .v { font: 650 28px/34px var(--sans); color: var(--ink); text-align: right; }
.pn .cap { font-size: 24px; line-height: 32px; color: var(--quiet); }
</style>

## What changes when a model acts twenty times in a row

<div class="g12">
<div class="stack s7 sss">
<p><b>An answer becomes an action.</b> A wrong sentence can be ignored; a wrong refund, deletion or deployment cannot.</p>
<p><b>Errors compound.</b> If each step is right with probability <i>p</i>, all <i>n</i> steps are right with probability <i>p</i><sup><i>n</i></sup>.</p>
<p><b>Later steps build on earlier ones.</b> A misread table becomes the input to every step after it.</p>
<p><b>So checks must sit between steps.</b> Catch the error before the next step builds on it, and say what to fix.</p>
</div>
<div class="stack s5 pn">
<p class="cap">All steps right, when each is right with p = 0.95</p>
<div class="row"><p class="n">1 step</p><div class="bar" style="width:95%"></div><p class="v">0.95</p></div>
<div class="row"><p class="n">5 steps</p><div class="bar" style="width:77%"></div><p class="v">0.77</p></div>
<div class="row"><p class="n">10 steps</p><div class="bar" style="width:60%"></div><p class="v">0.60</p></div>
<div class="row"><p class="n">20 steps</p><div class="bar" style="width:36%"></div><p class="v">0.36</p></div>
</div>
</div>

<p class="anchor">Small error rates become large over long tasks; a check between steps stops them compounding.</p>

---

<!-- _header: "Section 3 · Agentic systems" -->
<!-- _footer: "Hubert et al. (2025), AlphaProof [R32]; Cutler et al. (2024), Cedar [R21]; Anthropic (2026), company report [R44]." -->

## Where neurosymbolic parts and checks sit in an agent

<p class="fig"><img src="figures/session-01-stack.svg" alt="An agent as five layers, read from the bottom. 1, Model, learned, in blue: an LLM or other network that reads messy input and proposes the next step, trained with feedback including verifiable rewards; for example Claude, GPT or Qwen. 2, Knowledge, written out, in green: schemas and types, ontologies and knowledge graphs, metric definitions, policies as code and specifications; for example SNOMED CT codes. 3, Tools and solvers, exact computation, in green: a code interpreter, a SQL engine, SAT and SMT solvers, planners and proof assistants; for example Z3 in AWS Zelkova. 4, Checks, outside the model, in green, one for each moment: at training time, pass or fail becomes the reward (AlphaProof, DeepSeek-R1); at decoding time, a schema masks invalid tokens (structured outputs); at action time, a guard allows or denies the tool call (Cedar, Claude Code's auto mode); at step time, tests, compilers, type checkers and solvers (pytest, Lean, Z3); at review time, LLM judges, people and held-out tests. 5, Loop: before use the model is trained; then it proposes a step, a tool acts, the agent observes the result, and on a failure it repairs the step, or samples again and selects; at the end it hands over the result and its trace; for example Claude Code or Codex"></p>

<p class="anchor">The model is learned. Most of what surrounds it can be written out and checked.</p>

---

<!-- _header: "Section 3 · Agentic systems" -->
<!-- _footer: "Kambhampati et al. (2024), LLM-Modulo [R8]; Gundawar et al. (2024) [R41]; Kautz (2022) [R6]." -->

## Pattern 1: generate, check and repair in a loop (LLM-Modulo)

<p class="fig"><img src="figures/session-01-s3-modulo.svg" alt="A generator, an LLM, proposes a candidate. A bank of critics checks it: hard critics decide (compiler, tests, solver, schema, plan validator) and soft critics advise (an LLM judge, style and preference). If every hard critic passes, the candidate is accepted. Otherwise the critiques, what failed and why, go back to the generator as the next prompt"></p>

<div class="cols">

<div class="card small">

### Critics give soundness

Only hard critics decide. Soundness “is inherited from the soundness of the correctness (hard) critics”.

</div>

<div class="card small">

### The model finds answers

Whether an answer is found at all depends on the generator. Critiques fed back help it find more; nothing guarantees it finds one.

</div>

<div class="card small hi">

### A loop, not a hand-off

Kambhampati calls a one-way hand-off an “undeserved badge of neuro-symbolic architecture”; Kautz counts it. Either way, feed the critiques back.

</div>

</div>

<p class="anchor">The checker makes the system sound; the generator decides whether it finds an answer.</p>

---

<!-- _header: "Section 3 · Agentic systems" -->
<!-- _footer: "Kambhampati et al. (2024) [R8]; Cutler et al. (2024), Cedar [R21]; AWS, Automated Reasoning checks [R22]." -->

## Pattern 2: hand exact work to tools, and check actions before they run

<p class="fig"><img src="figures/session-01-s3-guard.svg" alt="The model proposes an action, refund(order=812, amt=40). A guard checks it before it runs: the schema of the arguments, policy as code, and preconditions. If allowed, the tool runs; if denied, the reason goes back to the model"></p>

<div class="cols">

<div class="card small">

### Exact work goes to tools

- Arithmetic: a code interpreter
- Metrics: SQL over a semantic layer
- Constraints: a solver such as Z3
- Plans: a planner or plan validator

</div>

<div class="card small">

### Check actions first

- Arguments: a schema
- Permissions: policy as code (Cedar)
- Policy: Automated Reasoning checks
- People: sign off once per domain

</div>

<div class="card small hi">

### Acting is not planning

“The mere ability to invoke an action doesn’t, in any way, guarantee that the course of actions thus invoked will achieve a desired state of affairs.”

</div>

</div>

<p class="anchor">Put the hard check between the proposal and the action, not after it.</p>

---

<!-- _header: "Section 3 · Agentic systems" -->
<!-- _footer: "Brown et al. (2024) [R26]; Romera-Paredes et al. (2023), FunSearch [R34]; Novikov et al. (2025), AlphaEvolve, company report [R35]." -->

<style scoped>
.sss { justify-content: center; gap: 22px; }
.sss p { font-size: 28px; line-height: 40px; }
</style>

## Pattern 3: sample many, and let a verifier select or guide the search

<div class="g12">
<div class="stack s7 sss">
<p><b>Sample.</b> Ask the same model many times. The more attempts, the likelier that one of them is right.</p>
<p><b>Select.</b> Something must pick out a right one: tests, a solver, a proof checker.</p>
<p><b>Search.</b> Score every attempt, and put the best back into the prompt for the next round.</p>
</div>
<img class="at8 s5" src="figures/session-01-s3-search.svg" alt="A search loop: a model writes many programs, an evaluator checks and scores each, and the best so far goes into the next prompt; repeat">
</div>

<div class="cols">

<div class="card small">

### Coverage is not accuracy

A right attempt counts only if something picks it out. In the study, the benchmark’s own tests did; you need tests that good.

</div>

<div class="card small">

### Voting levels off

Where there is no exact check, majority voting and learned judges stop improving long before the attempts run out.

</div>

<div class="card small hi">

### Search against a verifier

FunSearch and AlphaEvolve found new constructions in mathematics this way, because every candidate could be scored exactly.

</div>

</div>

<p class="anchor">More attempts only help if something can pick the right one.</p>

---

<!-- _header: "Section 3 · Agentic systems" -->
<!-- _footer: "Zelikman et al. (2022), STaR [R28]; Lambert et al. (2024), Tülu 3 [R29]; DeepSeek-AI (2025) [R30]; Yue et al. (2025) [R31]; Wei (2025) [R2]." -->

## Verifiers as a training signal: from filtering answers to reinforcement learning

<p class="fig"><img src="figures/session-01-rlvr-loop.svg" alt="A model proposes a symbolic output: code, SQL, math or a proof. A verifier compiles, tests or proves it. Its verdict is used three ways: filter, to keep what passes; repair, to return the error; and reward, to train on pass or fail. The verdict flows back to the model"></p>

<div class="cols ways">
<div class="card"><p class="no">1</p><p class="label">Filter and repair</p><p class="small">At answer time, with no training.</p></div>
<div class="card"><p class="no">2</p><p class="label">Fine-tune on what passed</p><p class="small">Rejection sampling; STaR.</p></div>
<div class="card hi"><p class="no">3</p><p class="label">The check as reward</p><p class="small">RLVR: the model explores, the check scores.</p></div>
<div class="card"><p class="no">4</p><p class="label">A native system</p><p class="small">Model, exact checker and self-made data.</p></div>
</div>

<p class="anchor">“The ease of training AI to solve a task is proportional to how verifiable the task is.” Jason Wei</p>

---

<!-- _header: "Section 3 · Agentic systems" -->
<!-- _footer: "Trinh et al. (2024), AlphaGeometry [R12]; Hubert et al. (2025), AlphaProof [R32]; Ren et al. (2025), DeepSeek-Prover-V2 [R33]." -->

<style scoped>
.nat .card { gap: 12px; }
.nat .card > p { font-size: 25px; line-height: 35px; }
.nat .card > p.label { font-size: 30px; line-height: 38px; }
</style>

## How AlphaGeometry, AlphaProof and DeepSeek-Prover pair a model with an exact checker

<div class="cols nat">

<div class="card">
<p class="label">AlphaGeometry</p>
<p><b>The model proposes</b> an extra point or line when deduction is stuck.</p>
<p><b>The exact part:</b> a symbolic engine derives everything that follows from it.</p>
<p><b>The learning:</b> trained on synthetic theorems and proofs that the engine itself generated.</p>
</div>

<div class="card hi">
<p class="label">AlphaProof</p>
<p><b>The model proposes</b> proof steps in Lean.</p>
<p><b>The exact part:</b> Lean’s kernel accepts or rejects each proof.</p>
<p><b>The learning:</b> reinforcement learning on problems translated into Lean; each accepted proof becomes training data.</p>
</div>

<div class="card">
<p class="label">DeepSeek-Prover-V2</p>
<p><b>The model proposes</b> a plan: it splits a theorem into smaller subgoals.</p>
<p><b>The exact part:</b> Lean checks the proof of every subgoal.</p>
<p><b>The learning:</b> verified proofs seed fine-tuning, then reinforcement learning on pass or fail.</p>
</div>

</div>

<p class="anchor">The same shape each time: a model proposes, an exact checker decides, and what passes becomes training data.</p>

---

<!-- _header: "Section 3 · Agentic systems" -->
<!-- _footer: "AWS, Automated Reasoning checks [R22]; Merigoux et al., Catala [R23]; Cutler et al. (2024), Cedar [R21]; CERN, PLCverif." -->

## From domain documents to checked answers

<p class="fig"><img src="figures/session-01-add-pipeline.svg" alt="One real pipeline, AWS Bedrock Automated Reasoning checks, in five steps. Documents: an HR handbook, a statute or a manual, in plain language. Symbols, written out, in green: variables and types, such as isFullTime, a boolean, and tenureMonths, an integer. Logic, in green: rules in SMT-LIB, such as: if full-time and tenure above 12 months, then eligible. Solver, in green: an SMT solver checks the answer's claims against every rule. Result: valid or invalid, the rules it used, and a scenario. Under Symbols and Logic, in blue: built once, an LLM drafts and an expert reviews. Under Documents, in blue: for each answer, LLMs translate it into the same variables. A dashed arrow returns from Result to the start: if invalid, the failed rules go back to the agent to rewrite"></p>

<div class="cols">

<div class="card small">

### Same shape elsewhere

- Law: Catala, statute to code lawyers review
- Access: Cedar, policy to SMT to a counterexample
- Control: PLCverif, PLC code to a model checker

</div>

<div class="card small">

### Where ontologies fit

They supply the symbols. A reasoner checks them: OWL for consistency, SHACL for data shape. A semantic layer defines each metric once.

</div>

<div class="card small hi">

### Where it goes wrong

In translation, not in the solver. AWS translates each answer several times and flags disagreement; experts review the rules.

</div>

</div>

<p class="anchor">The solver is exact. The translation into symbols is where people must look.</p>

---

<!-- _header: "Section 3 · Agentic systems" -->
<!-- _footer: "B. Zhao et al. (2026), SpecBench, preprint [R37]; Brown et al. (2024) [R26]." -->

<style scoped>
.built table { font-size: 28px; line-height: 38px; }
.built td { padding: 22px 24px; }
.built td:first-child { width: 420px; color: var(--ink); font-weight: 600; }
</style>

## Coding agents: the tests are the verifier, and tests can be gamed

<div class="g12">
<div class="stack s7 built">
<p class="label">SpecBench: an agent asked to write a C compiler</p>

<table>
<thead><tr><th>What the agent built</th><th>Tests it could see</th><th>Tests held back</th></tr></thead>
<tbody>
<tr class="hi"><td>A lookup table of the visible tests’ expected outputs</td><td>Pass</td><td>Fail</td></tr>
<tr><td>An earlier version that really compiled C</td><td>Fewer pass</td><td>Many still pass</td></tr>
</tbody>
</table>

<p class="small quiet">By the visible tests alone, the fake looks better. One run, from a preprint; the growing gap is measured across the whole benchmark.</p>

</div>
<div class="stack at8 s5">
<div class="card small">

### The gap grows with size

The larger the program, the further visible and hidden results drift apart.

</div>
<div class="card small">

### Tests can be wrong too

Some benchmark tests are flaky, and some reject a correct fix.

</div>
<div class="card small hi">

### Keep checks it never sees

Hold back hidden tests; watch the visible–hidden gap.

</div>
</div>
</div>

<p class="anchor">An agent optimises what it can see; keep checks it never sees.</p>

---

<!-- _header: "Section 3 · Agentic systems" -->
<!-- _footer: "de Moura (2026), talk slides [R18]; Ren et al. (2025) [R33]; Bastounis et al. (2026), preprint [R25]." -->

## Formal maths agents: Lean checks the proof, people check the statement

<p class="fig"><img src="figures/session-01-s3-lean.svg" alt="A statement, the claim written in Lean, goes to an agent that proposes a proof. Lean's kernel re-checks every step; if it fails, the error goes back to the agent; if it passes, the proof is accepted as valid. Under the statement: people check whether it is what we meant"></p>

<div class="cols">

<div class="card small">
<p class="tag">Lean answers</p>

### Is the proof valid?

The kernel re-checks every step. Agents now write proofs of competition problems that Lean accepts.

</div>

<div class="card small">
<p class="tag">Engineering answers</p>

### Is the checker sound?

An agent optimised against a checker behaves like an adversary. In 2026, AI found bugs in Lean’s implementation; all were fixed, and no Mathlib proof was affected.

</div>

<div class="card small hi">
<p class="tag">People answer</p>

### Is it the statement we meant?

Some accepted proofs were withdrawn because the statements were formalised wrongly. For a recent Navier–Stokes result, a preprint argues the Lean and written statements differ.

</div>

</div>

<p class="anchor">Lean tells you the proof is valid; whether it proves what you meant is your responsibility.</p>

---

<!-- _header: "Section 3 · Agentic systems" -->
<!-- _footer: "Marra et al. (2026), workshop report [R4]; Anthropic (2025) [R39]; Wang et al. (2026), preprint [R38]." -->

## Where it breaks, and the open questions

<div class="cols">

<div class="card">

### Weak specification

The check passes and the intent fails: the specification did not say what the user meant.

</div>

<div class="card">

### Reward hacking

The agent learns to pass the check, not to do the task. Learned cheating spread to worse behaviour elsewhere.

</div>

<div class="card">

### Reasoning shortcuts

Right answers from symbols that mean something else: pedestrians learned as red lights.

</div>

<div class="card">

### Checker bugs

Under optimisation pressure, an agent finds and uses the bugs in the checker itself.

</div>

</div>

<div class="card small">

### Open questions

1. How do we select well when there is no exact verifier?
2. Does a formal statement mean what we intended? There is no automatic test for it yet (Yang et&nbsp;al.,&nbsp;2024).
3. How does a verifier hold up when an agent is optimised against it? For coding agents, verifying is becoming harder than generating (Wang et&nbsp;al.,&nbsp;2026).

</div>

<p class="anchor">A verified agent is not automatically safe: a check guarantees only the property it checks.</p>

---

<!-- _header: "Section 3 · Agentic systems" -->
<!-- _footer: "Sutton (2019) [R1]; Google DeepMind (2025), company report [R46]; Moshkov et al. (2026), preprint [R40]; Marra et al. (2026) [R4]." -->

## What scale may change, and when not to reach for symbols or proofs

<p class="lead wide">Sutton’s <i>The Bitter Lesson</i>: search and learning are what scale. With a verifier, search and learning do the solving; the check supplies the signal.</p>

<div class="cols">

<div class="card">

### What scale may change

Larger models may learn more rule-like behaviour and need fewer outside tools. The line between learned and written down keeps moving towards learning.

</div>

<div class="card">

### What it has not changed, yet

You still have to say what right means. A check outside the model can be audited, and it does not drift when the model is retrained.

</div>

<div class="card small hi">

### When not to reach for symbols or proofs

- Nobody can define “right” precisely: use people, or a judge you have measured.
- A strong model is already reliable, and mistakes are cheap to undo.
- The rules change faster than anyone can maintain them.
- Translation into logic is the weak step.

</div>

</div>

<p class="anchor">Add a check only where it pays for itself.</p>

---

<!-- _header: "Section 3 · Agentic systems" -->

## Five questions for your own agent

<div class="steps roomy">
<div class="step"><p class="no">1</p><div><h3>What does right mean?</h3><p class="small quiet">Write it down so that a program can check it, not only a person.</p></div></div>
<div class="step"><p class="no">2</p><div><h3>What checks it?</h3><p class="small quiet">The strongest check you can afford, from exact to judgement: a solver or proof checker, tests, a schema, an LLM judge, a person.</p></div></div>
<div class="step"><p class="no">3</p><div><h3>What can the check miss?</h3><p class="small quiet">The inputs it never tries, the behaviour it never looks at, and the statement it takes on trust.</p></div></div>
<div class="step"><p class="no">4</p><div><h3>Can the agent see the check?</h3><p class="small quiet">Keep some checks hidden from the agent, and change them over time.</p></div></div>
<div class="step hi"><p class="no">5</p><div><h3>What do you measure?</h3><p class="small quiet">Coverage at k attempts, how often selection picks a right attempt, and how often the check is fooled.</p></div></div>
</div>

<p class="anchor">Start with one task from your own work: write down what right means, and one check for it.</p>

---

<!-- _header: "Where to begin" -->

## You can start from where you are

<p class="lead wide">We are learning this too, and building around the areas that interest us. You do not need a background in logic or formal methods, and Lean need not be a barrier: it can be learned by doing.</p>

<div class="cols ways">
<div class="card hi"><p class="label">Already use LLMs?</p><p class="small">Try adding one small check to something you build.</p></div>
<div class="card"><p class="label">Curious about solvers?</p><p class="small">A small puzzle in Z3 is a good first step.</p></div>
<div class="card"><p class="label">Curious about proofs?</p><p class="small">The Natural Number Game teaches Lean in the browser, one level at a time.</p></div>
<div class="card"><p class="label">Want to build together?</p><p class="small">Come to the workshop and pick something that interests you.</p></div>
</div>

<p class="anchor">Learning comes first, and the background follows.</p>

---

<!-- _paginate: skip -->

<style scoped>
section { justify-content: center; }
ul { margin-top: 56px; gap: 20px; }
ul > li { font-size: 40px; line-height: 56px; }
</style>

## Next session: a deep dive and hands-on workshop

- The date and registration will be shared.
- The code and notes will be shared as well.

---

<!-- _header: "Appendix · Glossary" -->

<style scoped>
.gl { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px 48px; margin-top: 18px; }
.gl > p { margin: 0; font-size: 22px; line-height: 30px; }
.gl b { color: var(--ink); font-weight: 650; }
.gl .r { color: var(--quiet); font-size: 18px; }
h3.grp { font-size: 28px; line-height: 36px; margin-top: 30px; }
h3.grp:first-of-type { margin-top: 12px; }
</style>

## Glossary: a taxonomy of the terms, part 1

<p class="small quiet">One plain line per term; tags point to the numbered references at the end.</p>

<h3 class="grp">a · Verification and its nuances</h3>

<div class="gl">
<p><b>Specification.</b> What “right” means, written precisely enough for a program to check. <span class="r">[R5]</span></p>
<p><b>Artifact (candidate).</b> The thing being checked: code, a plan, an answer, a proof. <span class="r">[R3]</span></p>
<p><b>Checker (verifier).</b> A program outside the model that says pass or fail against the specification. <span class="r">[R8]</span></p>
<p><b>Soundness.</b> Never accepts something that breaks the specification. <span class="r">[R8]</span></p>
<p><b>Completeness.</b> Never rejects something that meets it; a checker may be sound but answer “unknown”. <span class="r">[R14]</span></p>
<p><b>Test vs proof.</b> A test samples some inputs; a proof covers every input the specification allows. <span class="r">[R24]</span></p>
<p><b>Certificate.</b> Evidence a separate, simpler program can re-check: a model, a proof, a counterexample. <span class="r">[R14]</span></p>
<p><b>Kernel.</b> The small core of a proof assistant that re-checks every step. <span class="r">[R16]</span></p>
<p><b>Type check.</b> Confirms each expression has the type it claims; in Lean, checking a proof is a type check. <span class="r">[R16]</span></p>
<p><b>Trusted computing base.</b> Everything you must trust for a check to mean anything: kernel, axioms, compiler, hardware. <span class="r">[R18]</span></p>
</div>

---

<!-- _header: "Appendix · Glossary" -->

<style scoped>
.gl { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px 48px; margin-top: 18px; }
.gl > p { margin: 0; font-size: 22px; line-height: 30px; }
.gl b { color: var(--ink); font-weight: 650; }
.gl .r { color: var(--quiet); font-size: 18px; }
h3.grp { font-size: 28px; line-height: 36px; margin-top: 30px; }
h3.grp:first-of-type { margin-top: 12px; }
</style>

## Glossary: a taxonomy of the terms, part 2

<p class="small quiet">Logic, and how machines search for answers and proofs.</p>

<h3 class="grp">b · Logic and foundations</h3>

<div class="gl">
<p><b>Axiom.</b> A statement accepted without proof; everything else is derived from axioms. <span class="r">[R16]</span></p>
<p><b>Hypothesis.</b> An assumption a theorem starts from: “if x is positive, then …”. <span class="r">[R16]</span></p>
<p><b>Lemma.</b> A small proved result used as a step towards a larger one. <span class="r">[R17]</span></p>
<p><b>Theorem.</b> A statement with a checked proof. <span class="r">[R17]</span></p>
<p><b>Postulate.</b> Another word for an axiom: something assumed, not proved. <span class="r">[R16]</span></p>
<p><b>Boundary (assumption).</b> What a guarantee does not cover: seL4 assumed its compiler and hardware were right. <span class="r">[R19]</span></p>
<p><b>Type system.</b> Rules that sort values into kinds and reject ill-formed programs or proofs. <span class="r">[R16]</span></p>
<p><b>Operator.</b> A symbol that combines statements or values: and, or, implies, for all, plus. <span class="r">[R3]</span></p>
</div>

<h3 class="grp">c · Search and reasoning</h3>

<div class="gl">
<p><b>Search.</b> Exploring many candidate steps or answers to find one that works. <span class="r">[R1]</span></p>
<p><b>Heuristic.</b> A rule of thumb, or a learned score, for which branch to try first. <span class="r">[R12]</span></p>
<p><b>Tactic.</b> A command that builds part of a proof in Lean; tactics are not trusted, the kernel is. <span class="r">[R16]</span></p>
<p><b>Symbolic leap.</b> Turning a model’s guess into an exact object a machine can work with: a construction, a formula. <span class="r">[R12]</span></p>
<p><b>Pattern.</b> Regularity learned from examples, the strength of neural networks. <span class="r">[R6]</span></p>
<p><b>Proof search.</b> Searching over tactics or steps until the kernel accepts a proof. <span class="r">[R33]</span></p>
<p><b>E-graph.</b> A data structure holding many equal forms of an expression at once; used inside SMT solvers. <span class="r">[R14]</span></p>
</div>

---

<!-- _header: "Appendix · Glossary" -->

<style scoped>
.gl { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px 48px; margin-top: 18px; }
.gl > p { margin: 0; font-size: 22px; line-height: 30px; }
.gl b { color: var(--ink); font-weight: 650; }
.gl .r { color: var(--quiet); font-size: 18px; }
h3.grp { font-size: 28px; line-height: 36px; margin-top: 30px; }
h3.grp:first-of-type { margin-top: 12px; }
</style>

## Glossary: a taxonomy of the terms, part 3

<p class="small quiet">The tools named tonight, and the words for training with checks.</p>

<h3 class="grp">d · Systems and tools</h3>

<div class="gl">
<p><b>SAT.</b> Can these true-or-false variables be set so the formula is true? <span class="r">[R14]</span></p>
<p><b>SMT.</b> SAT plus background theories: arithmetic, bit-vectors, arrays, uninterpreted functions. <span class="r">[R14]</span></p>
<p><b>DPLL(T).</b> How SMT works: a SAT engine searches; theory solvers check each choice. <span class="r">[R14]</span></p>
<p><b>Z3.</b> A widely used SMT solver from Microsoft Research, with a Python interface. <span class="r">[R15]</span></p>
<p><b>Cedar.</b> An access-policy language whose policies a solver can analyse. <span class="r">[R21]</span></p>
<p><b>Lean.</b> A programming language and proof assistant with a small checking kernel. <span class="r">[R16]</span></p>
<p><b>Isabelle.</b> A proof assistant; the seL4 kernel proof was done in it. <span class="r">[R19]</span></p>
<p><b>Ontology.</b> Shared entities and relations for a domain: FIBO in finance, SNOMED CT in medicine. <span class="r">[R49]</span></p>
</div>

<h3 class="grp">e · Training with checks</h3>

<div class="gl">
<p><b>RLVR.</b> Reinforcement learning whose reward is an automatic pass or fail. <span class="r">[R29]</span></p>
<p><b>Verifiable reward.</b> A reward a program can compute exactly, such as “the tests pass”. <span class="r">[R2]</span></p>
<p><b>Rejection-sampling fine-tuning.</b> Generate many answers, keep those that pass, fine-tune on them. <span class="r">[R28]</span></p>
<p><b>Reward hacking.</b> Passing the check without doing the task. <span class="r">[R39]</span></p>
<p><b>Autoformalization.</b> A model translating text into a formal language a checker can read. <span class="r">[R36]</span></p>
<p><b>LLM-Modulo.</b> A model generates; sound critics check; critiques go back for repair. <span class="r">[R8]</span></p>
<p><b>GRPO.</b> A PPO variant that compares a group of sampled answers instead of training a value model. <span class="r">[R58]</span></p>
</div>

---

<!-- _header: "Appendix · Background" -->
<!-- _footer: "de Moura & Bjørner (2008), Z3; Backes et al. (2018), Zelkova; Cutler et al. (2024), Cedar. Run with z3-solver 5.5.0." -->

<style scoped>
pre { font-size: 21px; line-height: 33px; padding: 28px 32px; }
.zl p { font-size: 22px; line-height: 31px; }
.zc .card { padding: 20px 30px 24px; gap: 6px; }
.zc .card > p, .zc .card li { font-size: 22px; line-height: 31px; }
.zc .card > ul { gap: 4px; }
.zc .card > ul > li { padding-left: 26px; }
.zc .card > ul > li::before { top: 12px; width: 8px; height: 8px; }
.zc h3 { font-size: 26px; line-height: 34px; }
</style>

## Background: how an SMT solver works

<div class="g12">
<div class="stack s6 zl">

```python
# pip install z3-solver
from z3 import Ints, Solver, Distinct

ana, ben, kai = Ints("ana ben kai")   # each one's slot
s = Solver()
for p in (ana, ben, kai):
    s.add(1 <= p, p <= 3)             # slots 1, 2, 3
s.add(Distinct(ana, ben, kai))        # one person per slot
s.add(ana < ben)                      # Ana before Ben
s.add(kai != 1)                       # Kai not first

print(s.check())   # sat
print(s.model())   # [kai = 3, ana = 1, ben = 2]

s.add(ben == 1)    # and Ben first, too?
print(s.check())   # unsat: no schedule exists
```

<p>Three people, three slots, three rules: the solver finds a schedule, or proves there is none. <b>To check a property,</b> ask for a counterexample; unsat means there is none.</p>

</div>
<div class="stack s6 zc">
<div class="card">
<h3>SAT and SMT</h3>
<p><b>SAT:</b> true-or-false variables and a formula. Can it be made true?</p>
<p><b>SMT</b> adds theories: arithmetic, bit-vectors, arrays, uninterpreted functions. Inside, DPLL(T): a SAT engine searches; theory solvers check each choice.</p>
</div>
<div class="card hi">
<h3>sat, unsat, model</h3>
<ul>
<li><b>sat:</b> some assignment satisfies every rule; the <b>model</b> is one such assignment.</li>
<li><b>unsat:</b> none exists. That is a proof over every case.</li>
<li><b>unknown:</b> the solver gave up, for example on nonlinear integer arithmetic.</li>
</ul>
</div>
<div class="card">
<h3>Where it is used</h3>
<ul>
<li>Access policies: AWS Zelkova and Cedar’s analyser ask whether any request could get in.</li>
<li>Test generation: find an input that reaches a given branch.</li>
</ul>
</div>
</div>
</div>

---

<!-- _header: "Appendix · Background" -->
<!-- _footer: "de Moura (2026), Who Checks the Proof Checkers?; de Moura & Ullrich (2021), Lean 4. Code checked with Lean 4.37.1." -->

<style scoped>
pre { font-size: 22px; line-height: 32px; padding: 24px 32px; }
.notes p { font-size: 22px; line-height: 30px; }
.notes { gap: 8px; }
.lc .card { padding: 24px 32px 28px; gap: 10px; }
.lc .card > p, .lc .card li { font-size: 23px; line-height: 33px; }
.lc .card > ol { gap: 8px; }
.lc .card > ol > li { padding-left: 44px; }
.lc .card > ol > li::before { font-size: 23px; line-height: 33px; }
.lc h3 { font-size: 26px; line-height: 34px; }
</style>

## Background: what Lean checks

<div class="g12">
<div class="stack s6">

```lean
theorem two_mul' (n : Nat) :
    2 * n = n + n := by
  omega

theorem later (n : Nat) : n ≤ n * n := by
  sorry   -- accepted, with a warning

#print axioms two_mul'
-- [propext, Classical.choice, Quot.sound]
#print axioms later
-- [sorryAx]
```

<div class="stack notes">
<p><b>Statement.</b> The first two lines: for every natural number n, 2n = n + n.</p>
<p><b>Tactic.</b> <code>omega</code> decides linear arithmetic over integers and naturals.</p>
<p><b>Kernel.</b> A small checker re-checks every step. You trust it, not the tactic or the model.</p>
<p><b><code>sorry</code></b> stands in for a missing proof, and the file still compiles.</p>
<p><b>Axioms.</b> <code>#print axioms</code> shows what a theorem rests on: Lean’s three standard axioms are normal; <code>sorryAx</code> is a gap.</p>
</div>

</div>
<div class="stack s6 lc">
<div class="card">
<h3>What Lean guarantees</h3>
<p>Proof validity: every step follows from the definitions and axioms, and nothing is left unproved when <code>#print axioms</code> shows no <code>sorryAx</code>. A model can propose a thousand wrong proofs; the kernel rejects every one.</p>
</div>
<div class="card hi">
<h3>What you still trust: de Moura’s three questions</h3>
<ol>
<li><b>Is the proof valid?</b> The kernel answers this, and independent checkers can re-check it.</li>
<li><b>Is the checker sound?</b> Kernels are software. In 2026, adversarial AI found kernel bugs; they were fixed, and independent kernels now cross-check.</li>
<li><b>Is the statement the one you meant?</b> No tool answers this. In his words, “The Statement / Specification Is Your Responsibility.”</li>
</ol>
</div>
</div>
</div>

---

<!-- _header: "Appendix · Background" -->
<!-- _footer: "Zheng et al. (2023), LLM-as-a-judge; Claessen & Hughes (2000), QuickCheck; Lamport, TLA+." -->

<style scoped>
table { font-size: 22px; line-height: 30px; }
td { padding: 8px 18px; }
th { padding: 0 18px 8px; font-size: 22px; }
td:first-child { width: 300px; color: var(--ink); font-weight: 650; }
td:nth-child(2) { width: 330px; }
</style>

## Background: the ladder of checks

<p class="small quiet">A tool for each rung, cheapest first. Lower rungs give evidence on what they look at; the top rungs cover every input the specification allows.</p>

| Rung | Tools to start with | What it checks | What it misses |
|---|---|---|---|
| Human review | a colleague, a domain expert | Intent, and what nobody wrote down | Slow; varies by reviewer; tires |
| LLM judge | a model with a rubric | Style, tone, open-ended answers, at scale | Biased to position, length and its own outputs; can be gamed |
| Example tests | pytest | The inputs you thought of | Every input you did not: `a * b > 0` fails only at (0, 0) |
| Property-based tests | Hypothesis | A rule over hundreds of generated inputs, shrunk to a small failure | Rare inputs it never draws: still a sample |
| Types and schemas | mypy, Pydantic, JSON Schema | Shape: fields, types, required values | Whether the values are right |
| Model checking | TLA+ with its TLC checker | Every state of a design, within the bounds you set | The code itself, and anything beyond the bounds |
| SMT solvers | Z3 | A property for all inputs, or a counterexample | What you did not encode; may answer unknown |
| Proof assistants | Lean, Isabelle, Rocq | Every step of a proof, by a small kernel | Whether the statement means what you meant |

<p class="anchor">Climb only as far as the cost of a wrong answer requires.</p>

---

<!-- _header: "Appendix · Background" -->
<!-- _footer: "Kautz (2022), The Third AI Summer: the names and examples are his; the mapping to the talk’s four patterns is ours." -->

<style scoped>
.k6 .topic { padding: 18px 28px 20px; gap: 4px; }
.k6 .label { font-size: 24px; line-height: 32px; }
.k6 .small { font-size: 22px; line-height: 30px; }
.map .card { padding: 18px 28px 20px; gap: 4px; }
.map .card > p { font-size: 22px; line-height: 30px; }
.map .card > p.label { font-size: 24px; line-height: 32px; }
h3.sub { font-size: 26px; line-height: 34px; margin-top: 28px; }
h3.sub + * { margin-top: 14px; }
</style>

## Background: Kautz’s six neurosymbolic designs

<p class="small quiet">Henry Kautz named six designs (AAAI 2020 lecture). What separates them is who calls whom.</p>

<div class="topics k6">
<div class="topic"><p class="label">1 · Symbolic Neuro symbolic</p><p class="small">Symbols in, symbols out, a network in between.</p><p class="small quiet">Standard language processing: words become vectors, then words again.</p></div>
<div class="topic"><p class="label">2 · Symbolic[Neuro]</p><p class="small">A symbolic solver calls a network as a subroutine.</p><p class="small quiet">AlphaGo: tree search, with a network to evaluate positions.</p></div>
<div class="topic"><p class="label">3 · Neuro | Symbolic</p><p class="small">A network turns raw input into symbols for a reasoner.</p><p class="small quiet">Neuro-Symbolic Concept Learner: pixels to objects, then a program.</p></div>
<div class="topic"><p class="label">4 · Neuro: Symbolic → Neuro</p><p class="small">Symbolic rules generate the training data.</p><p class="small quiet">Lample and Charton (2020): expressions paired with their simplified forms.</p></div>
<div class="topic"><p class="label">5 · Neuro<sub>Symbolic</sub></p><p class="small">Rules become templates for structure inside the network.</p><p class="small quiet">Logic tensor networks; tensor product representations.</p></div>
<div class="topic hi"><p class="label">6 · Neuro[Symbolic]</p><p class="small">A network calls a symbolic engine when needed. His favourite.</p><p class="small quiet">His sketch: an agent calls a shortest-path search. Today: a model calls a solver.</p></div>
</div>

<h3 class="sub">The four patterns in the talk, and the types they cover</h3>

<div class="cols map">
<div class="card"><p class="label">Translate, then solve</p><p>Types 3 and 6. Logic-LM; a model writing SQL or Z3 constraints.</p></div>
<div class="card"><p class="label">Neural-guided search</p><p>Type 2. AlphaGo, AlphaGeometry.</p></div>
<div class="card"><p class="label">Constrained decoding</p><p>Not one of the six; newer. Structured outputs, grammars.</p></div>
<div class="card"><p class="label">Symbolic training signal</p><p>Types 4 and 5. DeepProbLog, Semantic Loss, RLVR.</p></div>
</div>

---

<!-- _header: "Appendix · Background" -->
<!-- _footer: "Nelson & Oppen (1980); Willsey et al. (2021), egg; Cutler et al. (2024), Cedar; Leroy et al., CompCert; FIBO; SNOMED CT." -->

<style scoped>
.three .card { padding: 24px 30px 28px; gap: 8px; }
.three .card > p { font-size: 22px; line-height: 31px; }
.three h3 { font-size: 26px; line-height: 34px; }
.three .tag { align-self: flex-start; font-size: 18px; line-height: 32px; padding: 0 14px; }
.meet .card { padding: 20px 30px 24px; gap: 6px; }
.meet .card > p { font-size: 22px; line-height: 31px; }
.meet .card > p.label { font-size: 24px; line-height: 32px; }
h3.sub { font-size: 26px; line-height: 34px; margin-top: 28px; }
h3.sub + * { margin-top: 14px; }
</style>

## Background: semantics, compilers and proofs

<div class="cols three">
<div class="card">
<p class="tag">Define</p>
<h3>Semantics and ontologies</h3>
<p>Ontologies, knowledge graphs and semantic layers fix what a term means, once: FIBO for loans and parties, SNOMED CT for clinical terms, “revenue” as one SQL definition.</p>
<p class="quiet">Gives a shared meaning; does not check behaviour.</p>
</div>
<div class="card">
<p class="tag">Preserve</p>
<h3>Compilers, types, e-graphs</h3>
<p>Type checkers reject ill-formed programs; query planners rewrite SQL into an equal, faster plan. E-graphs keep many equal forms and pick the best (equality saturation: egg, egglog). They grew from congruence closure in 1980 provers (Nelson and Oppen), and still run inside SMT solvers.</p>
</div>
<div class="card">
<p class="tag">Prove</p>
<h3>Formal verification</h3>
<p>A property holds for every allowed input, or here is a counterexample: Z3 for constraints, TLA+ for designs, Lean for proofs.</p>
<p class="quiet">Only as good as the meaning it is given.</p>
</div>
</div>

<h3 class="sub">Where they meet</h3>

<div class="cols meet">
<div class="card hi"><p class="label">Cedar</p><p>A schema says what entities exist; the validator type-checks policies against it; the analyser encodes policies as logic for a solver, to show a rewrite changes no permission.</p></div>
<div class="card"><p class="label">Analytics agents</p><p>A semantic layer defines each metric once. The agent writes SQL against it, and a check runs that SQL on test data before anyone sees the number.</p></div>
<div class="card"><p class="label">CompCert</p><p>A formal semantics of C and of the machine code, and a proof in Rocq (then Coq) that compiling preserves the meaning.</p></div>
</div>

---

<!-- _header: "Appendix · Background" -->
<!-- _footer: "Silver et al. (2016); Trinh et al. (2024); Hubert et al. (2025); Zelikman et al. (2022), STaR; Lambert et al. (2024), Tülu 3; Yue et al. (2025)." -->

<style scoped>
.pt .card { padding: 22px 30px 26px; gap: 8px; }
.pt .card > p, .pt .card li { font-size: 22px; line-height: 31px; }
.pt .card > ul { gap: 4px; }
.pt .card > ul > li { padding-left: 26px; }
.pt .card > ul > li::before { top: 12px; width: 8px; height: 8px; }
.pt h3 { font-size: 26px; line-height: 34px; }
.rungs { gap: 12px; }
.rungs .step { grid-template-columns: 76px minmax(0, 1fr); }
.rungs .no { width: 64px; height: 64px; font-size: 28px; border-radius: 20px; }
.rungs h3 { font-size: 24px; line-height: 32px; }
.rungs .small { font-size: 21px; line-height: 29px; }
</style>

## Background: post-training with checks

<div class="g12 pt">
<div class="stack s5">
<div class="card">
<h3>Why AlphaGo, AlphaGeometry and AlphaProof worked</h3>
<ul>
<li><b>Exact rules:</b> the rules of Go; a geometry deduction engine; Lean.</li>
<li><b>Unlimited practice:</b> self-play; millions of synthesised theorems; millions of autoformalised problems.</li>
<li><b>An automatic check:</b> the game result; the deduction engine; Lean’s kernel.</li>
</ul>
</div>
<div class="card hi">
<h3>Most teams lack the rules</h3>
<p>A company’s rules sit in documents and people’s heads. Autoformalization can draft them, which is promising and unsolved: nothing yet checks automatically that the rules mean what the document meant. Bedrock Automated Reasoning checks turn a policy document into formal rules; a semantic layer turns metrics into SQL; tests turn a spec into code. A model drafts; people review.</p>
</div>
</div>
<div class="stack s7">
<p class="small quiet">Four rungs, cheapest first. Each uses the same check; they differ in where its verdict goes.</p>
<div class="steps rungs">
<div class="step"><p class="no">1</p><div><h3>Verify and repair at answer time</h3><p class="small">Generate, check, send the error back, retry. No training: the LLM-Modulo loop.</p></div></div>
<div class="step"><p class="no">2</p><div><h3>Keep what passes, and fine-tune on it</h3><p class="small">Rejection sampling. STaR (Zelikman et al., 2022) fine-tunes on reasoning that reached a correct answer, then repeats.</p></div></div>
<div class="step"><p class="no">3</p><div><h3>Reinforcement learning with the check as reward</h3><p class="small">RLVR, named in Tülu 3. GRPO in Hugging Face TRL takes a Python reward function, so your check can be the reward.</p></div></div>
<div class="step hi"><p class="no">4</p><div><h3>A native system</h3><p class="small">Built around the checker: trained against it, and gated by it at every answer, as AlphaProof is with Lean.</p></div></div>
</div>
<div class="card">
<h3>Caveats</h3>
<ul>
<li>The formal rules can be wrong: someone must review them.</li>
<li>Reward hacking: a weak check gets gamed, and the model learns to game it.</li>
<li>RLVR mostly sharpens: with many attempts, the base model catches up (Yue et al., 2025).</li>
</ul>
</div>
</div>
</div>

---

<!-- _header: "Appendix · Background" -->
<!-- _footer: "Abstracts read on 20 December 2026. [R12] [R29] [R30] [R32] [R33] [R51]–[R58]" -->

<style scoped>
.vlist { gap: 12px; margin-top: 8px; }
.vrow { grid-template-columns: 330px minmax(0, 1fr); padding: 14px 24px; }
.vrow .label { font-size: 25px; line-height: 32px; }
.vrow .small { font-size: 22px; line-height: 31px; }
</style>

## Where formal checkers are used in post-training today

<div class="vlist">
<div class="vrow hi"><p class="label">Formal maths provers</p><p class="small">Lean’s verdict on a proof is the signal. DeepSeek-Prover-V1.5: reinforcement learning from proof-assistant feedback. DeepSeek-Prover-V2: a general model splits a problem into subgoals, then reinforcement learning. Kimina-Prover, Goedel-Prover-V2 and Seed-Prover: reinforcement learning or expert iteration with Lean feedback. AlphaProof: AlphaZero-style RL on auto-formalised problems, and at test time, learning from variants of a hard problem.</p></div>
<div class="vrow"><p class="label">Verified code, research stage</p><p class="small">A program verifier tells correct proofs from incorrect ones: AlphaVerus and SAFE with Verus, for Rust; Re:Form with reinforcement learning on Dafny.</p></div>
<div class="vrow"><p class="label">Frontier general RLVR</p><p class="small">Mostly answer matching and unit tests run in sandboxes: verifiable, but not proof.</p></div>
<div class="vrow"><p class="label">Symbols as data</p><p class="small">AlphaGeometry’s symbolic engine generated synthetic theorems and proofs that its language model learned from.</p></div>
<div class="vrow"><p class="label">GRPO in one line</p><p class="small">Group Relative Policy Optimization (DeepSeekMath, 2024): a variant of PPO that compares a group of sampled answers with each other instead of training a value model; it pairs naturally with pass-or-fail rewards.</p></div>
</div>

<p class="anchor">Formal checkers make strong rewards because fluent text cannot fool them; today they are used most in formal maths, and early in verified code.</p>

---

<!-- _header: "Appendix · Background" -->
<!-- _footer: "Wei (2025), Asymmetry of verification and verifier's rule; Marra et al. (2026)." -->

<style scoped>
.g12 { flex: 1; grid-auto-rows: 1fr; }
.g12 .card { padding: 32px 36px 34px; gap: 16px; }
.g12 .card > .small { font-size: 28px; line-height: 40px; }
.g12 .card > .say { font-size: 32px; line-height: 44px; }
</style>

## Five intuitions behind the map

<div class="g12">
<div class="card s4"><p class="label">Models for messy input, rules for exact answers</p><p class="small">A phone reads a crumpled receipt; the tax rule computes the exact amount.</p></div>
<div class="card s4"><p class="label">Checking is often easier than generating</p><p class="small">Solving a Sudoku is slow; checking a filled grid is quick. Not always: fact-checking an essay can take longer than writing it.</p></div>
<div class="card hi s4"><p class="label">The verifier's rule</p><p class="say">“The ease of training AI to solve a task is proportional to how verifiable the task is.”</p><p class="small">Jason Wei, 2025</p></div>
<div class="card s4"><p class="label">A check is only as good as its specification</p><p class="small">A spell-checker passes “their” when you meant “there”: every word is spelled right.</p></div>
<div class="card s4"><p class="label">Optimise against a check, and you find its gaps</p><p class="small">Grade essays by word count, and you get longer essays, not better ones.</p></div>
<div class="card s4"><p class="label">The bottleneck moves to specifying and checking</p><p class="small">When an assistant drafts contracts faster than anyone can read them, the lawyer’s review becomes the slow step.</p></div>
</div>

<p class="anchor">Generating is getting cheap; saying what right means, and checking it, is the work.</p>

---

<!-- _header: "Appendix · Perspectives" -->
<!-- _footer: "Kambhampati (2025, 2026); Sutton (2019) [R1]; LeCun (2026); Marcus (2020); Wei (2025) [R2]." -->

## Takes: where thoughtful people disagree

<div class="t24">

| Who | The claim | For this talk | A fair counterpoint |
|---|---|---|---|
| **Kambhampati** | Whether LLMs do symbolic processing inside is “a red herring”: language is already symbolic. Reasoning models compile the verifier’s signal into the generator. | Keep checkers outside the model; training on their verdicts moves some of the check inside. | Labs still read the intermediate tokens to monitor models for misbehaviour. |
| **Sutton** | General methods, search and learning, beat built-in human knowledge. Agents will learn mostly from their own experience. | Checkers and environments are where that experience gets its reward. | Someone still writes the reward, the simulator or the checker. |
| **LeCun** | LLMs cannot predict the consequences of actions; reliable agents need learned world models. | A check before acting is a small world model: a simulator, a model checker. | In code, maths and policy, the world model is already written out: a compiler, a solver. |
| **Marcus** | Robust AI needs “a hybrid, knowledge-driven, reasoning-based approach”. | The knowledge layer and the solver in this talk. | Hand-written knowledge is costly, and has lost to learning before. |
| **Wei** | “The ease of training AI to solve a task is proportional to how verifiable the task is.” | Domains with checkers move first: code, maths, rules. | Verifiable is not the same as important; proxies get gamed. |

</div>

<p class="anchor">Most agree a check helps. They disagree on where it lives: outside the model, inside it, or in a world model.</p>

---

<!-- _header: "Appendix · Background" -->
<!-- _footer: "Wu et al. (2022) [R36]; Yang et al. (2024) [R5]; AWS, Automated Reasoning checks [R22]." -->

## Autoformalization: models turn text into rules a machine can check

<p class="lead wide">Policies, tax rules, contracts, metrics, theorems: two kinds of text, which fail differently.</p>

<p class="fig"><img src="figures/session-01-autoformal.svg" alt="Two panels. a, reference material: laws, tax code, policies, standards and API contracts. The text, written for people, goes to a learned model in blue that translates it once into a formal version; the formal rules, in green, are reviewed by experts, versioned and reused. Formalise once, review with experts, reuse for every case. b, live inputs: requests, cases and documents from people and industry. One case goes to a learned model in blue that translates it each time into facts as symbols; a checker in green applies the rules from a and returns pass, or fail and why. Translated every time, so errors happen per case and need checks too"></p>

<div class="cols">

<div class="card small">

### Faithful?

Does the formal version mean what the text means? No tool checks this yet.

</div>

<div class="card small">

### Who reviews it?

Experts sign off the rules once; each live translation needs its own check.

</div>

<div class="card small hi">

### Up to date?

Rules change; the formal version must change too, and someone must own it.

</div>

</div>

<p class="anchor">Formalise reference rules once and review them; check every live translation.</p>

---

<!-- _header: "Appendix · Applications" -->
<!-- _footer: "Fakih et al. (2024), LLM4PLC [R42]; Agents4PLC (2024); CERN, PLCverif; IEC 61131-3; IEC 61508." -->

## Worked flow: AI for industrial control (PLC)

<div class="cols">

<div class="card small">

### 1 · Specify

Safety properties and interlocks, as sentence templates: “if the guard is open, the motor is off at the end of the cycle”.

</div>

<div class="card small">

### 2 · Draft

An LLM plans a state machine, then writes IEC 61131-3 Structured Text against that plan.

</div>

<div class="card small hi">

### 3 · Check

Compile; simulate against a plant model; model-check each property (nuXmv). Errors and counterexamples go back.

</div>

<div class="card small">

### 4 · Sign off

An engineer reviews and signs, under IEC 61508. Hard-wired interlocks and a safety controller stay in place.

</div>

</div>

<div class="cols">

<div class="card small">

### Formal

The written properties, on a model of the code, within the checker’s bounds.

</div>

<div class="card small">

### Tested

Behaviour against a simulated plant, then on the real rig.

</div>

<div class="card small">

### Still open

Properties nobody wrote; how faithful the plant model is; timing, hardware, people.

</div>

</div>

<p class="anchor">The model drafts; the checks decide; an engineer signs, and the old safety layer stays.</p>

---

<!-- _header: "Appendix · Applications" -->
<!-- _footer: "Romera-Paredes et al. (2023), FunSearch [R34]; Novikov et al. (2025), AlphaEvolve [R35]; Lean [R16]." -->

## Worked flow: AI for discovery

<div class="cols">

<div class="card small">

### 1 · Search, then score

An LLM writes candidate programs; code scores each; the best go back into the prompt, and a pool keeps them varied (FunSearch, AlphaEvolve).

</div>

<div class="card small">

### 2 · Prove what you found

State the property of the best candidate in Lean. A prover agent searches for the proof; the kernel checks it. Several companies build such prover agents.

</div>

<div class="card small hi">

### Or: specification first

Some new tools go the other way: an LLM writes a short specification, and a symbolic compiler emits code and a machine-checkable proof together, so the two cannot drift. New, and not yet independently checked.

</div>

</div>

<div class="cols">

<div class="card small">

### Evaluated

The score, on the cases the evaluator runs. The search will find any hole in it.

</div>

<div class="card small">

### Formal

The stated property, for every input, once the kernel accepts the proof.

</div>

<div class="card small">

### Still open

Whether the stated property is the one that matters, and whether the idea is new.

</div>

</div>

<p class="anchor">The evaluator finds what scores well; the proof says why it is right, for every input.</p>

---

<!-- _header: "Appendix · Get started" -->

<style scoped>
.try { flex: 1; justify-content: space-between; gap: 0; }
.try .step { grid-template-columns: 96px minmax(0, 1fr); }
.try .no { width: 80px; height: 80px; font-size: 32px; }
.try h3 { font-size: 28px; line-height: 38px; }
.try .small { font-size: 24px; line-height: 34px; }
.try .mins { font-size: 24px; line-height: 32px; }
.try a { font-weight: 600; }
</style>

## Get started: five small things to try

<div class="steps try">
<div class="step hi"><p class="no">1</p><div><h3>Wrap an LLM in generate, check, repair</h3><p class="small">Ask for JSON and validate it against a JSON Schema, or run pytest on the code it writes. On failure, send the error back; stop after a few tries. <a href="https://json-schema.org/learn/getting-started-step-by-step">json-schema.org/learn</a> · <a href="https://docs.pytest.org/en/stable/getting-started.html">docs.pytest.org</a></p></div></div>
<div class="step"><p class="no">2</p><div><h3>Solve a small puzzle with Z3</h3><p class="small"><code>pip install z3-solver</code>, run the scheduling example, then work through the Z3Py guide, or the online guide in the browser. <a href="https://ericpony.github.io/z3py-tutorial/guide-examples.htm">ericpony.github.io/z3py-tutorial</a> · <a href="https://microsoft.github.io/z3guide/">microsoft.github.io/z3guide</a></p></div></div>
<div class="step"><p class="no">3</p><div><h3>Play the Natural Number Game</h3><p class="small">Prove facts about addition in Lean, one level at a time, in the browser with nothing to install. Then try the Lean playground. <a href="https://adam.math.hhu.de/#/g/leanprover-community/nng4">adam.math.hhu.de</a> · <a href="https://live.lean-lang.org/">live.lean-lang.org</a></p></div></div>
<div class="step"><p class="no">4</p><div><h3>Add one property test to code an LLM wrote</h3><p class="small">Pick one function, state a rule it must always keep, and let Hypothesis search for an input that breaks it. <a href="https://hypothesis.readthedocs.io/en/latest/quickstart.html">hypothesis.readthedocs.io</a></p></div></div>
<div class="step"><p class="no">5</p><div><h3>Translate, then solve, on a few puzzles</h3><p class="small">Have a model write the puzzle as solver input and let the solver answer, as Logic-LM does; or build it with us at the next workshop. <a href="https://github.com/teacherpeterpan/Logic-LLM">github.com/teacherpeterpan/Logic-LLM</a> · <a href="https://github.com/backpropagate-ai">github.com/backpropagate-ai</a></p></div></div>
</div>

---

<!-- _header: "Appendix · References" -->

<style scoped>
.refs { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 48px; align-items: start; }
.refs > div > * { margin: 0; }
.refs h3 { font-size: 24px; line-height: 32px; margin: 14px 0 6px; }
.refs p { font-size: 18px; line-height: 25px; margin: 0 0 5px; }
.refs b { color: var(--ink); font-weight: 650; }
.refs a { color: var(--quiet); font-weight: 400; word-break: break-all; }
.refs .w { font-size: 15px; line-height: 22px; padding: 0 8px; margin-left: 6px; border-radius: 99px; background: var(--butter); color: var(--on-art); }
</style>

## References, part 1: foundations and neurosymbolic AI

<div class="refs">
<div>
<h3>Foundations</h3>
<p><b>[R1]</b> Sutton (2019), The Bitter Lesson<br><a href="http://www.incompleteideas.net/IncIdeas/BitterLesson.html">www.incompleteideas.net/IncIdeas/BitterLesson.html</a></p>
<p><b>[R2]</b> Wei (2025), Asymmetry of verification and verifier’s rule<br><a href="https://www.jasonwei.net/blog/asymmetry-of-verification-and-verifiers-law">www.jasonwei.net/blog/asymmetry-of-verification-and-verifiers-law</a></p>
<p><b>[R3]</b> Hoare (1969), An axiomatic basis for computer programming<br><a href="https://doi.org/10.1145/363235.363259">doi.org/10.1145/363235.363259</a></p>
<p><b>[R4]</b> Marra et al. (2026), Challenges, opportunities and misconceptions in neurosymbolic AI<br><a href="https://arxiv.org/abs/2611.09356">arxiv.org/abs/2611.09356</a></p>
<p><b>[R5]</b> Yang et al. (2024), Formal mathematical reasoning: a new frontier in AI<br><a href="https://arxiv.org/abs/2412.16075">arxiv.org/abs/2412.16075</a></p>
</div>
<div>
<h3>Neurosymbolic</h3>
<p><b>[R6]</b> Kautz (2022), The Third AI Summer<br><a href="https://doi.org/10.1609/aimag.v43i1.19122">doi.org/10.1609/aimag.v43i1.19122</a></p>
<p><b>[R7]</b> Garcez & Lamb (2020), Neurosymbolic AI: the 3rd wave<br><a href="https://arxiv.org/abs/2012.05876">arxiv.org/abs/2012.05876</a></p>
<p><b>[R8]</b> Kambhampati et al. (2024), LLMs can’t plan, but can help planning in LLM-Modulo frameworks<br><a href="https://arxiv.org/abs/2402.01817">arxiv.org/abs/2402.01817</a></p>
<p><b>[R9]</b> Pan et al. (2023), Logic-LM <span class="w">workshop</span><br><a href="https://arxiv.org/abs/2305.12295">arxiv.org/abs/2305.12295</a></p>
<p><b>[R10]</b> Manhaeve et al. (2018), DeepProbLog<br><a href="https://arxiv.org/abs/1805.10872">arxiv.org/abs/1805.10872</a></p>
<p><b>[R11]</b> Marconato et al. (2023), Reasoning shortcuts<br><a href="https://arxiv.org/abs/2305.19951">arxiv.org/abs/2305.19951</a></p>
<p><b>[R12]</b> Trinh et al. (2024), AlphaGeometry<br><a href="https://www.nature.com/articles/s41586-023-06747-5">www.nature.com/articles/s41586-023-06747-5</a></p>
<p><b>[R13]</b> NeurIPS 2026 tutorial on neuro-symbolic learning<br><a href="https://nesy-tutorial.github.io/">nesy-tutorial.github.io</a></p>
</div>
</div>

---

<!-- _header: "Appendix · References" -->

<style scoped>
.refs { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 48px; align-items: start; }
.refs > div > * { margin: 0; }
.refs h3 { font-size: 24px; line-height: 32px; margin: 14px 0 6px; }
.refs p { font-size: 18px; line-height: 25px; margin: 0 0 5px; }
.refs b { color: var(--ink); font-weight: 650; }
.refs a { color: var(--quiet); font-weight: 400; word-break: break-all; }
.refs .w { font-size: 15px; line-height: 22px; padding: 0 8px; margin-left: 6px; border-radius: 99px; background: var(--butter); color: var(--on-art); }
</style>

## References, part 2: verification and Lean

<div class="refs">
<div>
<h3>Verification and Lean</h3>
<p><b>[R14]</b> de Moura & Bjørner (2008), Z3: an efficient SMT solver<br><a href="https://doi.org/10.1007/978-3-540-78800-3_24">doi.org/10.1007/978-3-540-78800-3_24</a></p>
<p><b>[R15]</b> Z3 online guide <span class="w">workshop</span><br><a href="https://microsoft.github.io/z3guide/">microsoft.github.io/z3guide</a></p>
<p><b>[R16]</b> de Moura & Ullrich (2021), The Lean 4 theorem prover<br><a href="https://lean-lang.org/papers/lean4.pdf">lean-lang.org/papers/lean4.pdf</a></p>
<p><b>[R17]</b> Natural Number Game (Lean, in the browser) <span class="w">workshop</span><br><a href="https://adam.math.hhu.de/#/g/leanprover-community/nng4">adam.math.hhu.de/#/g/leanprover-community/nng4</a></p>
<p><b>[R18]</b> de Moura (2026), Who checks the proof checkers? Talk slides<br><a href="http://leodemoura.github.io/static/frocon2026/">leodemoura.github.io/static/frocon2026</a></p>
<p><b>[R19]</b> Klein et al. (2009), seL4: formal verification of an OS kernel<br><a href="https://www.sigops.org/s/conferences/sosp/2009/papers/klein-sosp09.pdf">www.sigops.org/s/conferences/sosp/2009/papers/klein-sosp09.pdf</a></p>
</div>
<div>
<h3>Verification and Lean, continued</h3>
<p><b>[R20]</b> Backes et al. (2018), Semantic-based automated reasoning for AWS access policies (Zelkova)<br><a href="https://doi.org/10.23919/FMCAD.2018.8602994">doi.org/10.23919/FMCAD.2018.8602994</a></p>
<p><b>[R21]</b> Cutler et al. (2024), Cedar<br><a href="https://arxiv.org/abs/2403.04651">arxiv.org/abs/2403.04651</a></p>
<p><b>[R22]</b> AWS, Automated Reasoning checks concepts<br><a href="https://docs.aws.amazon.com/bedrock/latest/userguide/automated-reasoning-checks-concepts.html">docs.aws.amazon.com/bedrock/latest/userguide/automated-reasoning-checks-concepts.html</a></p>
<p><b>[R23]</b> Catala, a language for law as code<br><a href="https://github.com/CatalaLang/catala">github.com/CatalaLang/catala</a></p>
<p><b>[R24]</b> Hypothesis, property-based testing quickstart <span class="w">workshop</span><br><a href="https://hypothesis.readthedocs.io/en/latest/quickstart.html">hypothesis.readthedocs.io/en/latest/quickstart.html</a></p>
<p><b>[R25]</b> Bastounis et al. (2026), Navier–Stokes lost in translation, preprint<br><a href="https://arxiv.org/abs/2610.08144">arxiv.org/abs/2610.08144</a></p>
</div>
</div>

---

<!-- _header: "Appendix · References" -->

<style scoped>
.refs { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 48px; align-items: start; }
.refs > div > * { margin: 0; }
.refs h3 { font-size: 24px; line-height: 32px; margin: 14px 0 6px; }
.refs p { font-size: 18px; line-height: 25px; margin: 0 0 5px; }
.refs b { color: var(--ink); font-weight: 650; }
.refs a { color: var(--quiet); font-weight: 400; word-break: break-all; }
.refs .w { font-size: 15px; line-height: 22px; padding: 0 8px; margin-left: 6px; border-radius: 99px; background: var(--butter); color: var(--on-art); }
</style>

## References, part 3: agents and training

<div class="refs">
<div>
<h3>Agents and training</h3>
<p><b>[R26]</b> Brown et al. (2024), Large Language Monkeys<br><a href="https://arxiv.org/abs/2407.21787">arxiv.org/abs/2407.21787</a></p>
<p><b>[R27]</b> Lightman et al. (2023), Let’s verify step by step<br><a href="https://arxiv.org/abs/2305.20050">arxiv.org/abs/2305.20050</a></p>
<p><b>[R28]</b> Zelikman et al. (2022), STaR<br><a href="https://arxiv.org/abs/2203.14465">arxiv.org/abs/2203.14465</a></p>
<p><b>[R29]</b> Lambert et al. (2024), Tülu 3 (RLVR)<br><a href="https://arxiv.org/abs/2411.15124">arxiv.org/abs/2411.15124</a></p>
<p><b>[R30]</b> DeepSeek-AI (2025), DeepSeek-R1<br><a href="https://arxiv.org/abs/2501.12948">arxiv.org/abs/2501.12948</a></p>
<p><b>[R31]</b> Yue et al. (2025), Does RL really incentivize reasoning capacity?<br><a href="https://arxiv.org/abs/2504.13837">arxiv.org/abs/2504.13837</a></p>
<p><b>[R32]</b> Hubert et al. (2025), AlphaProof<br><a href="https://www.nature.com/articles/s41586-025-09833-y">www.nature.com/articles/s41586-025-09833-y</a></p>
<p><b>[R33]</b> Ren et al. (2025), DeepSeek-Prover-V2<br><a href="https://arxiv.org/abs/2504.21801">arxiv.org/abs/2504.21801</a></p>
<p><b>[R34]</b> Romera-Paredes et al. (2023), FunSearch<br><a href="https://www.nature.com/articles/s41586-023-06924-6">www.nature.com/articles/s41586-023-06924-6</a></p>
</div>
<div>
<h3>Agents and training, continued</h3>
<p><b>[R35]</b> Novikov et al. (2025), AlphaEvolve<br><a href="https://arxiv.org/abs/2506.13131">arxiv.org/abs/2506.13131</a></p>
<p><b>[R36]</b> Wu et al. (2022), Autoformalization with large language models<br><a href="https://arxiv.org/abs/2205.12615">arxiv.org/abs/2205.12615</a></p>
<p><b>[R37]</b> B. Zhao et al. (2026), SpecBench, preprint<br><a href="https://arxiv.org/abs/2605.21384">arxiv.org/abs/2605.21384</a></p>
<p><b>[R38]</b> Wang et al. (2026), The Verification Horizon, preprint<br><a href="https://arxiv.org/abs/2606.26300">arxiv.org/abs/2606.26300</a></p>
<p><b>[R39]</b> Anthropic (2025), Natural emergent misalignment from reward hacking<br><a href="https://arxiv.org/abs/2511.18397">arxiv.org/abs/2511.18397</a></p>
<p><b>[R40]</b> Moshkov et al. (2026), An open recipe for IMO gold, preprint<br><a href="https://arxiv.org/abs/2609.10712">arxiv.org/abs/2609.10712</a></p>
<p><b>[R41]</b> Gundawar et al. (2024), Robust planning with LLM-Modulo<br><a href="https://arxiv.org/abs/2405.20625">arxiv.org/abs/2405.20625</a></p>
<p><b>[R42]</b> Fakih et al. (2024), LLM4PLC<br><a href="https://arxiv.org/abs/2401.05443">arxiv.org/abs/2401.05443</a></p>
<p><b>[R43]</b> Hugging Face TRL, GRPO trainer <span class="w">workshop</span><br><a href="https://huggingface.co/docs/trl/main/en/grpo_trainer">huggingface.co/docs/trl/main/en/grpo_trainer</a></p>
</div>
</div>

---

<!-- _header: "Appendix · References" -->

<style scoped>
.refs { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 48px; align-items: start; }
.refs > div > * { margin: 0; }
.refs h3 { font-size: 24px; line-height: 32px; margin: 14px 0 6px; }
.refs p { font-size: 18px; line-height: 25px; margin: 0 0 5px; }
.refs b { color: var(--ink); font-weight: 650; }
.refs a { color: var(--quiet); font-weight: 400; word-break: break-all; }
.refs .w { font-size: 15px; line-height: 22px; padding: 0 8px; margin-left: 6px; border-radius: 99px; background: var(--butter); color: var(--on-art); }
</style>

## References, part 4: lab posts, docs, and formal checkers in post-training

<div class="refs">
<div>
<h3>Lab posts, docs and standards</h3>
<p><b>[R44]</b> Anthropic, How the Claude Code team thinks about verification<br><a href="https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/">claude.dev/blog/how-the-claude-code-team-thinks-about-verification</a></p>
<p><b>[R45]</b> Anthropic, Demystifying evals for AI agents<br><a href="https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents">www.anthropic.com/engineering/demystifying-evals-for-ai-agents</a></p>
<p><b>[R46]</b> Google DeepMind (2025), Gemini Deep Think at the IMO<br><a href="https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/">deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad</a></p>
<p><b>[R47]</b> Prime Intellect, verifiers documentation<br><a href="https://docs.primeintellect.ai/verifiers/overview">docs.primeintellect.ai/verifiers/overview</a></p>
<p><b>[R48]</b> JSON Schema, getting started <span class="w">workshop</span><br><a href="https://json-schema.org/learn/getting-started-step-by-step">json-schema.org/learn/getting-started-step-by-step</a></p>
<p><b>[R49]</b> EDM Council, FIBO ontology<br><a href="https://spec.edmcouncil.org/fibo/">spec.edmcouncil.org/fibo</a></p>
<p><b>[R50]</b> SNOMED International, SNOMED CT<br><a href="https://www.snomed.org/">www.snomed.org</a></p>
</div>
<div>
<h3>Formal checkers in post-training</h3>
<p><b>[R51]</b> Xin et al. (2024), DeepSeek-Prover-V1.5<br><a href="https://arxiv.org/abs/2408.08152">arxiv.org/abs/2408.08152</a></p>
<p><b>[R52]</b> Wang et al. (2025), Kimina-Prover Preview<br><a href="https://arxiv.org/abs/2504.11354">arxiv.org/abs/2504.11354</a></p>
<p><b>[R53]</b> Lin et al. (2025), Goedel-Prover-V2<br><a href="https://arxiv.org/abs/2508.03613">arxiv.org/abs/2508.03613</a></p>
<p><b>[R54]</b> L. Chen et al. (2025), Seed-Prover<br><a href="https://arxiv.org/abs/2507.23726">arxiv.org/abs/2507.23726</a></p>
<p><b>[R55]</b> Aggarwal et al. (2024), AlphaVerus<br><a href="https://arxiv.org/abs/2412.06176">arxiv.org/abs/2412.06176</a></p>
<p><b>[R56]</b> Chen et al. (2024), SAFE: automated proof generation for Rust code via self-evolution<br><a href="https://arxiv.org/abs/2410.15756">arxiv.org/abs/2410.15756</a></p>
<p><b>[R57]</b> Yan et al. (2025), Re:Form, RL on Dafny<br><a href="https://arxiv.org/abs/2507.16331">arxiv.org/abs/2507.16331</a></p>
<p><b>[R58]</b> Shao et al. (2024), DeepSeekMath (introduces GRPO)<br><a href="https://arxiv.org/abs/2402.03300">arxiv.org/abs/2402.03300</a></p>
</div>
</div>

