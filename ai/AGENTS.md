# AI and machine learning notes: context and working instructions

This file supplements the repository-root AGENTS.md. Follow its mathematical,
LaTeX, Git, and authorship conventions unless an AI/ML-specific rule
below adds detail. These are **personal study notes**, not a textbook rewrite
or a record of topics completed.

## Purpose and learning context

The owner is transitioning from senior software engineering toward possible
AI / ML research engineering. The long-term goal is to combine rigorous
mathematical understanding, programming, and empirical investigation.

Study follows the repository-wide `STUDY_ROUTINE.md`:
- **Morning:** TWO protected deep-focus sessions of systematic pure
  mathematics (currently Munkres compactness; next advanced analysis and
  linear algebra). This develops mathematical depth for its own sake **and**
  strengthens the foundation needed for more advanced AI. These sessions are
  not available for ad hoc applied work, even during an AI sprint.
- **Noon / afternoon, optionally evening:** career-focused AI/ML sprint
  centered on Cornell CS 4780, from theory to exercises, implementations,
  and experiments. Learn missing prerequisites just in time in this session,
  rather than interrupting the protected systematic mathematics study.
- **Putnam:** temporarily on hold to prioritize near-term AI job preparation.
  Do not assume daily problem-solving or prompt for it as an obligation.

Do not turn unfinished pure-math topics into prerequisites for beginning
AI or machine learning. Learn missing probability, statistics, matrix calculus, numerical
analysis, or optimization as needed. Applied study should steadily progress toward understanding,
implementing, and independently evaluating ML research papers.

## Scope, sources, and concept-first organization

Maintain **one AI and machine learning reference PDF** in `ai/`, spanning
machine learning, deep learning, and related AI methods. This is a personal
knowledge base, **not a set of notes per textbook**. Organize chapters by
durable concepts (such as probability and inference, optimization,
neural networks, training, evaluation, or architectures), not by books,
courses, or papers.

- **Current course guide:** Cornell CS 4780, using the Spring 2024 topic
  sequence with Fall 2018 notes and linked recordings. The combined self-study
  schedule is the Cornell tab in `LEARNING_ROADMAP.html`; source links are in
  `ai/README.md`. Archived course dates are source context, not personal
  deadlines. The course guides study, **not** the structure of the notes.
- **Supplementary course reference:** Princeton COS 324's open notes,
  including the linear-regression derivations already incorporated here.
  Retain their original source attributions when using this material.
- **Initial and ongoing reference:** Christopher M. Bishop and Hugh Bishop,
  *Deep Learning: Foundations and Concepts*. It supplied the initial
  uncertainty and probability material, but does not determine the document
  structure or future reading order.
- **Other books:** *Dive into Deep Learning* (D2L), especially its runnable
  PyTorch notebooks; Goodfellow, Bengio, and Courville, *Deep Learning*;
  Hastie, Tibshirani, and Friedman, *The Elements of Statistical Learning*;
  and other suitable sources. None needs to be read cover to cover.
- **Further sources:** course-assigned blog posts, explanatory web articles,
  research papers, official PyTorch documentation, implementations, and
  experiments as useful. A curated web reading may be the best source for
  intuition, but is not automatically authoritative for formal claims.

Switch sources freely and synthesize complementary explanations of one
concept into one coherent treatment; do not make source-specific chapters
or duplicate notes merely because the reading source changes.
Cite each source near the claims, examples, or derivations it supports,
with verified chapter, section, equation, or figure details where available.
Do not imply that all material is from Bishop merely because it was the
initial source.

Verify source chapter/section numbers, equation numbers, and attributions
against the actual material before recording them. Do not fabricate citations
or present a coding exercise as completed when it has not been run.


When following Princeton or any other curated course schedule, treat each
assigned web article or blog post as a **source for the relevant concept**,
not as a note or chapter heading in itself. Distinguish explanatory
intuition, formal results, and empirical claims, and verify the source
being cited.

Current practice follows the official Cornell CS 4780 exercises. Do not create
a separate exercise PDF or assign supplementary problems unless requested.

If supplementary practice is requested, use `ai/exercises/README.md`
as a topic-based pool of candidate practice
from publicly accessible course homework, textbook exercises, and
self-contained derivations. Select a few worthwhile problems instead of
completing multiple overlapping curricula. Discuss attempts before
revealing solutions, do not record unsolved exercises as solved, and
synthesize enduring mathematical ideas into the single PDF.

Prefer exercises actually published in freely accessible textbooks or
university assignments and notes. Place selected exercises at natural points
in the exposition, with the source, exact problem identifier (or section and
description for an unnumbered question), and a direct link beside the exercise.
Select exercises that reinforce the specific ideas already developed at their
placement, using tools introduced there or explicitly assumed as background.
Topical similarity alone is insufficient. Prefer difficulty from reasoning,
construction, or counterexamples within the current concepts; defer problems
whose main work introduces a later method, and retain them in the exercise
pool. Do not expand the exposition merely to justify a mismatched exercise.
State which parts are adaptations or added extensions. Label independently
formulated problems as supplements; do not attach a related reading as if it
were their exercise source. Public access does not imply an open license:
link to published problems when appropriate, and retain accurate attribution
and any applicable license information for adapted material.

## What belongs in the permanent notes

Write a **compact, coherent, mathematically rigorous reference** organized
by ideas. The purpose is to preserve what is true, why it works, how the idea
was derived, and what experiments reveal—not to paraphrase or transcribe
individual sources.

For a significant concept, consider these elements **only when valuable**:

1. **Question and motivation.** What problem does the method solve? What
   limitation or assumption motivates it?
2. **Precise setup.** Definitions, notation, dimensions/shapes, objective
   functions, assumptions, and statement of any result.
3. **Mathematical mechanism.** Key derivations and nontrivial steps that
   allow the argument to be reconstructed, rather than unexplained formulas.
   Explain which assumptions are used and where.
4. **Intuition and examples.** A small worked example, geometric or
   probabilistic interpretation, edge case, or counterexample when it adds
   insight. Keep intuition clearly distinct from proof.
5. **Computational connection.** A brief description of the implementation
   or experiment, with a stable link to the relevant code and any meaningful
   observations. Avoid duplicating long Python listings in LaTeX.
6. **Connections and questions.** Links to existing mathematics, comparisons
   to related methods, surprising limitations, or an unresolved question.

Not every topic requires every element. Prefer precise equations and concise
explanations over long transcripts, conversational scaffolding, or decorative
summaries. Preserve original insights, including useful failed approaches and
questions that expose a conceptual gap.

Use the repository's existing theorem-like environments where appropriate.
ML concepts often fit better as prose, equations, examples, and remarks than
as artificially formalized theorems. Define all symbols and tensor shapes
unambiguously; distinguish exact identities, approximations, heuristics, and
empirical observations.

## Separate theory from code and experimental records

The **LaTeX document** is the lasting conceptual reference. **Code and
notebooks** are executable evidence and practice; preferably keep them in a
separate experiments repository and link to them from the notes.

For a meaningful experiment, record enough to make the claim interpretable
and reproducible:
- Question or hypothesis; baseline and changed variable.
- Model, data source and train/validation/test splits.
- Loss, optimizer, hyperparameters, random seeds, and relevant environment.
- Metrics, plots or observations, including negative or inconclusive results.
- What the results do and do **not** establish; possible confounders.

Start with small, inspectable experiments: implement a model or gradient
calculation, validate against PyTorch/autograd or finite differences, then
vary one factor and investigate the behavior. A tutorial result is not the
same as an independently tested finding. Never invent metrics, imply that
code ran when it did not, or promote a hypothesis to a confirmed conclusion.

## Directory and PDF conventions

Keep the shared preamble and subject structure. Build **one PDF** from:

~~~text
ai/
  AGENTS.md                # Instructions for the combined subject
  main.tex                 # One LaTeX root and table of contents
  chapters/                # Stable, concept-oriented chapters
  scratch.md               # Questions and rough insights
  exercises/               # Optional longer derivations or exercise work
~~~

Use `make ai` to build `ai/build/main.pdf` locally. Add concept chapters
to this same `main.tex` regardless of source; do not create another
subject PDF for Bishop, D2L, individual papers, or other AI/ML material.
Create or split chapters only when the conceptual structure warrants it.
Preserve accurate source references and existing internal labels while
reorganizing. Do not commit build artifacts.

The scratch file holds rough attempts, questions, and reminders until
verified and synthesized. Do not interpret placeholders as completed learning.

## Working with ChatGPT / coding assistants

1. **Discuss before polishing.** The owner reads or experiments independently,
   shares questions, drafts, screenshots, or derivations, and works through
   ambiguities collaboratively. Do not automatically turn every exchange
   into permanent notes.
2. **Synthesize only durable insights.** Once an idea is understood, integrate
   definitions, derivations, examples, and discoveries into the right concept
   chapter. Check mathematical correctness and source attribution.
3. **Check the current repository.** Before *every edit*, read the latest
   user-edited files from the main branch, including the applicable AGENTS.md
   files. Preserve all intervening changes; never overwrite newer work with
   a stale generated version.
4. **Keep edits minimal and coherent.** Follow existing layout, labels,
   preamble, notation, and typography. Do not edit vendored LaTeX styling.
   Avoid unrelated refactoring and premature project infrastructure.
5. **Build and verify when feasible.** For LaTeX changes, run the existing
   build target if tools are available; otherwise say it was not compiled.
   For code changes, run suitable tests or explicitly report what is untested.
6. **Deliver and push.** Once an edit is requested and ready, commit/push
   changes to the existing repository branch (normally main) when access is
   available, without force-pushing or replacing concurrent edits. Provide
   the final file/repository link and a short plain-language explanation
   of changes and their mathematical rationale. No raw Git diff is needed.
   If a push cannot be performed, provide the revised files and say so.

## A successful study session

A useful session might include: reading any relevant source, deriving one
important formula, implementing a tiny example, testing a hypothesis, and
capturing one insight or gap. **It need not accomplish all five.** Notes
should serve understanding and future recall, not consume the time meant
for learning and experimentation.

Long-term success means being able to read a paper, reconstruct its central
mathematical ideas, implement the method, evaluate it critically, and explain
both the result and its limitations.
