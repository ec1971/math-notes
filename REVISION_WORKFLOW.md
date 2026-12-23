# Revision workflow: theory notes and example sheets

This guide captures the revision routine developed during Cambridge Part IA
study. Use it alongside [AGENTS.md](AGENTS.md) and
[EXERCISE_WORKFLOW.md](EXERCISE_WORKFLOW.md). It applies when the learner is
revisiting previously encountered mathematics, rather than undertaking an
entirely new course. The learner's explicit requests always take precedence.

## 1. Objective and resources

The immediate priority is understanding, consolidation, and independent
problem solving. Polished mathematical writing is a secondary skill to develop
through repeated exposure to good proofs, not a prerequisite for attempting
problems. Do not equate reading, recording a result, or recognizing a proof
with being able to reconstruct it independently.

- Use Daniel Naylor's Cambridge lecture notes as the usual review spine:
  retain the natural course sequence and review in manageable sections.
- Consult [the supplementary Cambridge notes](https://academic.micfong.space/) as the default supplementary reference across Cambridge subjects when a different derivation, synthesis, or clearer explanation is useful. If the relevant course or topic is unavailable, consult Dexter Chua's notes or another suitable source. Use rigorous textbooks (e.g. Munkres) for
  foundations or gaps; do not require a parallel textbook reading of every
  topic. Follow the learner's current choice of source.
- Use official Cambridge example sheets for independent practice. Prefer
  minimally scaffolded questions to heavily annotated supervision sheets.
  Guided sheets remain optional references, not a second required problem set.
- As of December 1, 2026, Differential Equations practice uses Christopher
  Thomas's Michaelmas 2026 official sheets, replacing Daniel Ng's 2021
  supervision sheets. Use the actual supplied sheet and its numbering; do not
  assume all subjects use the same edition. Prioritize unstarred questions;
  avoid duplicating equivalent exercises already completed.
- Use past papers later for exam-style consolidation.

## 2. Theory review

Work through familiar material in small units, distinguishing genuinely new
mathematics from applications of established results. Let the learner choose
what to reconstruct and what to revisit. For applied courses, prioritize
methods, hypotheses, formulas and computational fluency. Invoke established
foundation theorems with their relevant hypotheses rather than reproving
them unnecessarily. Defer fuller treatment to the natural course when it
is not needed for the present argument.

When a proof is unclear, locate the exact difficulty and recover the decisive
idea. Define composite functions explicitly when notation obscures dependencies;
distinguish a function, its input and its derivative. Follow the interactive
workflow in [AGENTS.md](AGENTS.md) and use
[selective proof anticipation](PROOF_ANTICIPATION.md) when helpful.

For any lasting TeX/PDF edit, follow the
**[Permanent Notes Editorial Handbook](PERMANENT_NOTES_GUIDE.md)** and
read the [approved sample](writing-samples.md). Consolidate at a natural
stopping point or on request; do not treat every exploratory exchange as
authorization to edit. The handbook governs decisions about proof detail,
exposition, source corrections, LaTeX structure and preservation of insights.

Maintain a compact formula sheet where one exists. Add requested reusable
formulas with their domain or convergence conditions; omit proofs and examples
unless asked. Do not confuse a formula reference with the theory notes.

## 3. Independent example-sheet practice

Follow the [exercise workflow](EXERCISE_WORKFLOW.md) for attempt-first
interaction, level of assistance, proof feedback and recording decisions.
In revision, the learner may use informal scratch work to reconstruct an
argument; correctness and independence matter more than immediately producing
a polished exam answer. Do not make the learner rewrite correct work solely
to improve tone. Exposure to good solutions should develop mathematical
writing gradually.

## 4. Exercise-writing examples

For permanent-note prose and proof detail, use the handbook. These short
examples instead illustrate feedback on completed exercise arguments: aim for
the economy of Rudin and explicit logical transitions of Munkres, without
omitting nontrivial reasoning.

Example of a concise justification for a finite sum in a difference
quotient: "Since \(x\) is fixed and every remaining term contains a
positive power of \(h\), each tends to zero as \(h\to0\). The sum is finite,
so it also tends to zero."

Example of tightening a hypothesis: instead of "assuming both continuous
and differentiable", write "Since \(u\) and \(v\) are differentiable at
\(x\), they are continuous at \(x\). By the sum and product laws for limits,
...".

Example of a polished, compact induction (Sheet 1, Q3(i)(b), 2026 DE):

> Put \(f(x)=xe^x\). Since
> \[
> \frac{d}{dx}[(x+k)e^x]=(x+k+1)e^x,
> \]
> it follows by induction that
> \[
> f^{(n)}(x)=(x+n)e^x\qquad(n=0,1,2,\ldots).
> \]

The base case is immediate from the definition of \(f\); the displayed
calculation contains the inductive step. For a less obvious base case,
state it explicitly. Use this as a model of economy rather than an
instruction to omit nontrivial reasoning.

## 5. What to preserve after practice

Follow the sheet-level revisit policy and technique/formula recording
conventions in [EXERCISE_WORKFLOW.md](EXERCISE_WORKFLOW.md). Routine exercises
may remain in chat; preserve selected answers on request and transferable
mathematics where it belongs. Record actual progress, not projected completion.

## Session handoff

A revision session should read this guide, AGENTS.md, the exercise workflow
when working on problems, and the relevant current subject files. Identify the actual course,
source edition, current section, and exercise number from the conversation
or supplied materials. If these are unavailable, do not invent them.
Resume at the learner's stated stopping point. Prioritize independent
understanding; provide precise, compact feedback; record only agreed
lasting material.
