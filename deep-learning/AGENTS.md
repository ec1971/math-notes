# Deep learning notes: context and working instructions

This file supplements the repository-root AGENTS.md. Follow its mathematical,
LaTeX, Git, and authorship conventions unless a deep-learning-specific rule
below adds detail. These are **personal study notes**, not a textbook rewrite
or a record of topics completed.

## Purpose and learning context

The owner is transitioning from senior software engineering toward possible
AI / ML research engineering. The long-term goal is to combine rigorous
mathematical understanding, programming, and empirical investigation.

Study follows the repository-wide `STUDY_ROUTINE.md`:
- **Morning:** TWO protected deep-focus sessions of pure mathematics (analysis,
  linear algebra, topology, algebra), independent of applied learning.
- **Noon / afternoon, optionally evening:** AI and applied mathematics, from
  theory to implementations and experiments; learn missing prerequisite
  mathematics just in time within this session, not by abandoning the
  applied subject.
- **Evening, when energy allows:** one Putnam-style problem attempt for fun,
  with no requirement to solve one every day.

Do not turn unfinished pure-math topics into prerequisites for beginning deep
learning. Learn missing probability, statistics, matrix calculus, numerical
analysis, or optimization as needed. Deep learning should steadily progress
toward being able to understand, implement, and independently evaluate ML
research papers.

## Sources and division of labor

- **Primary text:** Christopher M. Bishop and Hugh Bishop,
  *Deep Learning: Foundations and Concepts*. Its conceptual progression is
  the default reading path.
- **Implementation companion:** *Dive into Deep Learning* (D2L), especially
  runnable PyTorch notebooks. Use relevant notebooks selectively, rather
  than treating the book as another required cover-to-cover read.
- **Supplementary references:** Goodfellow, Bengio, and Courville,
  *Deep Learning*; Hastie, Tibshirani, and Friedman,
  *The Elements of Statistical Learning*. Consult for alternate derivations,
  conceptual context, or statistical depth.
- **Other resources:** official PyTorch documentation, research papers,
  and source code when genuinely useful. Distinguish authoritative statements
  from experimental claims and personal interpretations.

Verify source chapter/section numbers, equation numbers, and attributions
against the actual material before recording them. Do not fabricate citations
or present a coding exercise as completed when it has not been run.

## What belongs in the permanent notes

Write a **compact, coherent, mathematically rigorous reference** organized
by ideas. The purpose is to preserve what is true, why it works, how the idea
was derived, and what experiments reveal—not to paraphrase every paragraph
of Bishop.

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

## Proposed directory conventions

When the subject is initialized, follow the same structure as existing
subjects (and reuse the shared preamble/template rather than inventing a
new visual design):

~~~text
deep-learning/
  AGENTS.md                # This context/instruction file
  main.tex                 # Subject root and table of contents
  chapters/                # Concept-oriented LaTeX chapters
  scratch.md               # Capture queue, open questions, review notes
  exercises/               # Optional longer derivations or exercise work
~~~

Group chapters by stable concepts; Bishop's order can guide the reading,
but the final notes need not be a chapter-by-chapter transcription.
Use exact source references within chapters. Keep compiled PDFs and build
artifacts out of Git, in accordance with the root instructions.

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

A useful session might include: reading a Bishop section, deriving one
important formula, implementing a tiny example, testing a hypothesis, and
capturing one insight or gap. **It need not accomplish all five.** Notes
should serve understanding and future recall, not consume the time meant
for learning and experimentation.

Long-term success means being able to read a paper, reconstruct its central
mathematical ideas, implement the method, evaluate it critically, and explain
both the result and its limitations.
