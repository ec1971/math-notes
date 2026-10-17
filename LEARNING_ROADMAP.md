# Learning queue and roadmap

This is a **compass, not a deadline or productivity scorecard**. Read it alongside
[STUDY_ROUTINE.md](STUDY_ROUTINE.md). Protect the two morning abstract-math
sessions; use the applied session for Princeton COS 324 and hands-on work.
Putnam remains optional recreation.

This document tracks **what is current, what is next, and what counts as
progress**. It does not claim that any listed future material has been completed.

## Pure mathematics: a subject queue, not a timetable

There are no target finishing dates. It is enough to know the next attractive
subject without feeling pressure to rush the current one.

| Position | Subject | Scope / handoff |
| --- | --- | --- |
| **Current** | Munkres, *Topology*: compactness | Work through the compactness material carefully; capture key definitions, theorems, proof mechanisms, and exercise insights. This is a planned **switching point**, not a demand to finish all of topology. |
| **Next (pair)** | Advanced analysis | Choose the text and opening topic when ready; build the subject for its own mathematical depth, not merely as ML preparation. |
| **Next (pair)** | Linear algebra | Choose the text and opening topic when ready. Can occupy the other protected session or alternate with analysis. |
| **Parked / return when interesting** | Further topology and other pure mathematics | Keep an accessible queue, without interpreting parking as abandonment or failure. |

**Current handoff question:** What would make compactness feel understood
well enough to *choose* to move on? For example: being able to state the
definition clearly, reconstruct important arguments, and learn from selected
exercises. This does **not** mean solving every exercise or perfecting the
LaTeX notes.

When switching subjects, jot down any remaining topology questions in
`topology/scratch.md`, so they are safely parked rather than mentally carried
as unfinished obligations. The root-level queue tracks **subjects**;
subject-specific scratch files track **problems and insights**.

### How to update the pure-math queue

- Keep **one current subject or current pair**, a **small next queue**, and a
  **parked** section. Do not maintain elaborate progress percentages.
- On a meaningful transition, move subjects, add a one- or two-sentence
  handoff, and name the first topic to explore next.
- The notes themselves are the evidence of learning. No need to duplicate
  chapter checklists here. Do not infer progress from placeholder chapters.
- A change in interest is an acceptable reason to reorder or park a subject.

## AI and applied mathematics: a capability roadmap

**Current curriculum:** [Princeton COS 324, Fall 2026](https://princeton-cos324.github.io/),
following the [open COS 324 textbook](https://princeton-introml.github.io/).
Bishop is a supplementary reference. Permanent AI notes stay organized by
concept in `ai/`; the course does not dictate the PDF's structure.

The open textbook presents supervised learning (Chs. 1–5), unsupervised
learning (Chs. 6–9), deep learning (Chs. 10–12), reinforcement learning
(Chs. 13–15), and advanced topics (Chs. 16–17). Mathematics appendices
(Chs. 18–20) are references to use **just in time**, not a prerequisite
curriculum. Check the live Fall 2026 syllabus and reading assignments when
appropriate; they need not match the older textbook chapter-for-week.

| Stage | Focus | Evidence that the idea is usable |
| --- | --- | --- |
| **Current / near-term** | Linear regression, learning assumptions, least squares, generalization; then gradient descent and linear classification | Derive a core method and explain its assumptions; implement a small example; distinguish fitting training data from evaluating on unseen data. |
| **Next** | Broader supervised and unsupervised methods: clustering, low-dimensional representations, model comparison | Apply several methods to a small dataset; justify evaluation choices; explain where each method fails. |
| **Then** | Neural networks, backpropagation, CNNs | Implement/train a network; trace gradients; investigate one design or training choice with an experiment. |
| **Later** | Reinforcement learning; selected NLP/advanced subjects; paper reproduction | Explain and implement a basic RL algorithm or reproduce a manageable research result with caveats. |

**Grounded starting point:** Recent files in `ai/chapters/03-linear-models.tex`
already develop least squares and the geometry of the normal equations.
`ai/scratch.md` records follow-up questions. Treat this as evidence of
material developed in notes—not as proof that an entire chapter, assignment,
or project has been finished. Confirm current understanding in conversation
before changing its status.

### An indicative horizon, not a promise

If applied study remains regular, a useful **next 1–2 months** might consist
of the supervised-learning foundations plus a small working implementation.
In **roughly 3–4 months**, it could be reasonable to be comparing
supervised/unsupervised methods and beginning neural-network material.
In **roughly 6 months**, reaching neural networks and having a few
well-understood experimental notebooks would be meaningful progress.
Moving into reinforcement learning sooner is possible; slower, deeper
study is also acceptable.

These ranges are **calibration points, not required completion dates**.
The actual pace depends on exercises, coding, interest, and difficulty.
They should be revised from observed learning rather than treated as
targets to race against.

### What to track for AI (minimal)

For the **current idea only**, optionally record in `ai/scratch.md`:
- **Question or concept:** What am I trying to understand?
- **Evidence:** Could I derive/explain it, solve a problem, or reproduce a
  small result? What did I actually do?
- **Open gap / next action:** One useful next question, derivation, exercise,
  or experiment.

Learning an unfamiliar mathematical tool inside this session is part of
AI progress. Do not turn it into a detour through a full prerequisite course
or borrow from the two protected mathematics sessions.

## Reflection without pressure

**Daily 6 AM conversation:** Use one or two open-ended questions about
curiosity, insight, energy, or whether the study method is working. Do not
audit the queue or ask for completion evidence every morning.

**Occasional review (about every 2–4 weeks, or at a natural transition):**
1. In pure math, is the current subject still worth sustained attention?
   Is the next subject safely queued, so there is no reason to hurry?
2. In AI, what can I now *explain, derive, implement, or evaluate* that was
   harder a few weeks ago?
3. Is there a bottleneck (over-polishing notes, reading multiple sources
   unnecessarily, avoiding exercises, or spending too long stuck) that
   merits a **method** adjustment rather than more hours?
4. Is the routine still intellectually enjoyable and sustainable?

The goal is neither maximal coverage nor an endless foundation-building
phase. It is **reliable understanding, sustained curiosity, and gradually
increasing independent capability**.

## Transition log (fill in only when a transition actually happens)

| Date | Track | Moved from → to | Why / next question |
| --- | --- | --- | --- |
| — | — | — | No completed transitions recorded yet. |
