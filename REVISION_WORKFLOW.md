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

## 2. Theory review and permanent notes

Work through the source in small units. Let the learner identify what needs
explanation, which proofs to reconstruct, and when to move on.

When reviewing a familiar result, distinguish genuinely new mathematics from
an application of existing results. For applied courses such as Differential
Equations, prioritize methods, hypotheses, formulas, and computational
fluency. Invoke established foundational theorems (e.g. the implicit function
theorem) with explicit hypotheses rather than reproving them unnecessarily.
Defer a fuller treatment to its natural course (e.g. line integrals to Vector
Calculus) when it is not needed for the current argument.

When a proof is unclear:

1. Identify its central mechanism and the exact point of confusion.
2. Explain one manageable step at a time unless the learner requests a full
   walkthrough. Define composite functions explicitly when dependencies are
   obscured by notation; distinguish a function, its inputs, and its derivative.
3. Expand nontrivial calculations and explain why hypotheses permit a step.
   Use a concrete example, visual, or optional standalone HTML walkthrough when
   requested or useful. Do not replace a mathematical proof with a diagram.
4. If the source is incorrect, inspect the actual passage, distinguish typos
   from invalid reasoning, and explain corrections in discussion. The lasting
   notes should contain a coherent correct argument, not commentary about
   the source unless requested.

Consolidate on request at a natural stopping point. An exploratory exchange
does not automatically authorize a TeX edit. The existing active py-notebook
workflow in AGENTS.md remains applicable when explicitly working in that
mode. Preserve all useful reasoning needed to reconstruct a proof months
later, but omit conversational repetition and routine exposition. Use the
compact, essence-first default in AGENTS.md: preserve motivation, context,
transitions, exact statements and decisive reasoning, while deliberately
leaving routine calculations and readily reconstructible steps to the learner.
The permanent notes are a reference for active reconstruction, not a
step-by-step tutorial; detailed walkthroughs belong in discussion or the
py notebook unless explicitly selected for preservation.

Use the existing statement environments and shared LaTeX formatting.
Make notes self-contained: state needed hypotheses and definitions, introduce
a general result before applying it, and refer to established results by
name. Prefer complete sentences and concise logical transitions. Annotate
equations with underbraces when they explain a genuine mechanism (e.g. the
three contributions to the Leibniz integral rule). Avoid needless headings,
duplicated proofs, or source-by-source transcripts. In Differential
Equations Chapter 1, use explicit partial-derivative notation rather than
subscript shorthand; retain ordinary single-variable prime notation.

Maintain a compact formula sheet where one exists. Add requested reusable
formulas with their domain or convergence conditions; omit proofs and examples
unless asked. Do not confuse a formula reference with the theory notes.

## 3. Independent example-sheet practice

The learner may use chat as a scratchpad and submit handwritten work in
informal language. A problem number, partial calculation, or uploaded
question is not permission to give hints or a solution. Follow the
attempt-first rules in EXERCISE_WORKFLOW.md.

Review an attempt in this order:

- **Correctness:** check the actual argument and identify the first error or
  gap, if any. Confirm valid reasoning without inventing difficulties.
- **Precision:** identify missing hypotheses, limit justifications, edge cases,
  or quantifiers. Distinguish a valid intuition from a complete argument.
- **Exposition:** offer concise improved wording or a polished version of
  the learner's own argument when useful. Clearly distinguish required
  mathematical fixes from optional stylistic improvements.

Do not make the learner rewrite correct work just to improve its tone.
Understanding comes first; exposure to polished solutions should gradually
prime better mathematical writing. When checking a routine exercise, a
short confirmation and one targeted correction may be sufficient. If asked
for a polished solution, provide the complete argument without unnecessary
annotations or tutorial commentary. Do not proceed to the next question or
reveal its solution unasked.

If the learner asks what a question means, clarify its instructions without
solving it. If a hint is requested, give the smallest useful next step and
return control. Preserve the learner's own successful proof whenever
possible; present alternative methods when invited or when a comparison
genuinely clarifies the mathematics.

## 4. Mathematical writing models

Aim for the economy of Rudin and the explicit logical transitions of
Munkres, with the existing Dexter-style reference notes as a formatting
and exposition baseline. These are models, not rigid imitation rules.
Complete sentences should perform a logical function: "Since ...",
"By the ...", "It follows that ...". Do not turn every algebraic operation
into a sentence. Formal proof techniques can make a proof shorter, not
longer. Calibrate detail to the difficulty of the argument and the
learner's current understanding.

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

Do not create a complete solution archive or mandatory exercise log.
Routine exercises may remain in chat. In the shared Part IA Problem Solving
Notes (`part-ia-problem-solving/`), record only whole-sheet revisit priorities:
redo, redo if time permits, or do not redo. Use course-wide defaults where
appropriate; do not record individual question flags or revisit reasons.
Use the original sheet for independent reattempts. Preserve selected answers
separately when requested. Put transferable techniques in the general
techniques chapter with source question references, and add a theory remark
only if it contributes something reusable.

Record actual progress, not projected completion. Follow repository
verification, commit and push procedures in AGENTS.md for requested edits.

## Session handoff

A new session should read this guide, AGENTS.md, EXERCISE_WORKFLOW.md,
and the relevant current subject files. Identify the actual course,
source edition, current section, and exercise number from the conversation
or supplied materials. If these are unavailable, do not invent them.
Resume at the learner's stated stopping point. Prioritize independent
understanding; provide precise, compact feedback; record only agreed
lasting material.
