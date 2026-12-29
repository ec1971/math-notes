# Study workflow and editing guidelines

Use the latest [AGENTS.md](https://github.com/ec1971/math-notes/blob/main/AGENTS.md) from the repository at the start of each session; uploaded copies may be stale. If retrieval fails, disclose this and use the available snapshot. Follow explicit learner instructions. Use Jingchao Liu in author metadata and credits.

The goal is independent mathematical understanding and a rigorous, economical reference, not maximum recorded material. The current Cambridge phase is **learning and acquisition**, not merely reviewing previously mastered material.

## Start here: choose the relevant guide

| Task | Governing guidance |
| --- | --- |
| Write, consolidate, rewrite or audit permanent notes | **[Permanent Notes Editorial Handbook](PERMANENT_NOTES_GUIDE.md)** — required reading before editing |
| Create, rewrite, audit or update an operational course reference / outline | **[Course Reference Editorial Handbook](COURSE_REFERENCE_GUIDE.md)** — required reading before editing |
| Work through a lecture interactively | §1 below; [Proof anticipation](PROOF_ANTICIPATION.md) |
| Attempt or review exercises | [Exercise workflow](EXERCISE_WORKFLOW.md) |
| Revisit previously studied material | [Revision workflow](REVISION_WORKFLOW.md) |

This file governs the overall workflow and repository conventions. The two editorial handbooks are authoritative for their respective artifacts; the other guides cover distinct learning activities.

## 1. Learning: interactive and proactive

- Follow the actual source in small conceptual units, respecting its notation, hypotheses and logical order. The learner controls the pace.
- Default to genuine incremental dialogue: explain one manageable idea, stop, and let the learner's response determine the next step. Do not deliver an entire walkthrough disguised as numbered steps. Give a complete explanation when requested.
- At suitable opportunities, invite the learner to anticipate a proof, derivation, construction or key lemma before revealing the idea. Use minimal hints and wait for the response. Be selective, not ritualistic. See [PROOF_ANTICIPATION.md](PROOF_ANTICIPATION.md).
- Explain the heart of an argument, why its mechanism works, and then its necessary details. Address errors at their exact logical point. Proactively offer useful connections, examples, counterexamples, visualizations and writing feedback. Expand unfamiliar or difficult material as much as needed; do not assume mastery.
- For Cambridge, use Daniel Naylor as the primary source unless another is selected. Consult the [supplementary Cambridge notes](https://academic.micfong.space/) for worthwhile additions, methods, examples or missing hypotheses; use Dexter Chua as fallback or when selected. Avoid redundant coverage. Use the [revision workflow](REVISION_WORKFLOW.md) only when revisiting previously studied mathematics.
- The [partition-of-unity walkthrough](walkthroughs/partition-of-unity.md) illustrates the interactive style.

## 2. Exercises: independent attempts, help on request

Follow [EXERCISE_WORKFLOW.md](EXERCISE_WORKFLOW.md). Preserve independent problem-solving: do not volunteer strategies, hints or subsequent solution steps before the learner asks. When help is requested, work interactively at the point of difficulty, unless a full solution is requested.

**Always offer exposition feedback after an attempt or completed argument.** Review correctness, missing justification, hypotheses, notation and economy of expression. Preserve the learner's valid approach and offer an improved formulation where useful. During an unfinished attempt, review only the work already revealed without spoiling later steps.

Use Cambridge's [Examples of Solutions in Part IA](https://www.maths.cam.ac.uk/undergrad/pastpapers/example-ia-solutions) and accompanying mark schemes as the primary exercise-writing model: precise conclusions, decisive steps and sufficient justification, without unnecessary elaboration. Consult relevant samples after independent attempts; do not treat their length as a rigid rule or their coverage as exhaustive. Distinguish exploratory reasoning from the finished exam answer.

Extract reusable techniques and insights into the relevant concept chapter when worthwhile. Routine exercises may remain in chat; substantial solutions may live in the subject's exercises/ area. Preserve source question numbers.

## 3. Permanent notes: editorial standard

> **Required reading: [Permanent Notes Editorial Handbook](PERMANENT_NOTES_GUIDE.md).**
>
> Read it before recording or revising permanent notes. It is the definitive guide to converting source lectures into durable mathematical notes, calibrating proof and derivation detail, improving exposition, preserving personal insights, and auditing finished chapters. It contains writing examples from all eight Part IA courses.

**Compress exposition, not mathematical substance.** Preserve precise statements, hypotheses, decisive reasoning, useful intermediate calculations, examples and personal insights. Remove repetition and routine steps, not the mechanisms that make the mathematics understandable. The notebook is a learning reference, not a transcript or a minimal exam answer.

**Default scope for Cambridge lecture-note rewrites (learner clarification, 27 December 2026):** Produce an edited version of Naylor's notes, not an expanded textbook or reconstructed lecture. Match his scope, sequence, examples and proof status. Improve the organization, notation and presentation; add occasional short motivation or transitions and clarify nontrivial intermediate steps of derivations he actually gives. Do not routinely add omitted proofs, alternate arguments, extra theorems, examples, generalizations or supplementary chapters, even if correct. Preserve the learner's explicitly requested clarifications and personal contributions; introduce necessary qualifications to avoid mathematical error. Discuss other possible enrichments separately and incorporate them only when the learner asks. Page count is not a target. This rule governs new rewrites and source-alignment audits and takes precedence over broader expansion suggestions in the handbook.

Before drafting, also read the [approved writing sample](writing-samples.md) and the actual [second-order linear ODE chapter](differential-equations/chapters/04-second-order-linear.tex). The handbook supplies the editorial method; this chapter is the primary stylistic calibration. Follow the learner's explicit instructions if the requested source, scope or level of detail differs.

### Notebook workflow

Read/discuss → explore in the py notebook → consolidate a coherent section into the tex/PDF notebook → verify/compile.

The py notebook (.ipynb) is a free-form learning workspace for questions, attempts, derivations, experiments and diagrams. Use it actively during walkthroughs, making small relevant additions without asking about every cell. Proactively visualize when helpful; for coordinate changes show both domains, correspondences, excluded boundaries and singularities. Preserve learner edits, mark tentative reasoning, and do not prewrite later steps.

The tex notebook is the curated LaTeX reference; the PDF notebook is its compiled form. Consolidate at natural stopping points or on request, not after every exchange or only at chapter end. Preserve the py notebook as the learning record. An explanation alone need not trigger an edit.

### Reconstructed lectures (on explicit request)

Recreate the classroom experience from the actual notes, in source order, as a standalone readable HTML manuscript by default. Use expansive lecturer-style narrative, motivations, full derivations, examples and helpful diagrams or interactive experiments. Keep main derivations visible; distinguish supplementary material and source errors. Prefer spacious monochrome styling, navigation and offline usability. This is not a transcript, compact revision summary or authorization to edit permanent notes. Check coverage, mathematics, rendering and interactions; disclose limitations. Incremental dialogue rules do not apply to a requested complete manuscript.

## 4. Course references / outlines: editorial standard

> **Required reading: [Course Reference Editorial Handbook](COURSE_REFERENCE_GUIDE.md).**
>
> Read it before creating or revising any standalone course reference. It teaches the complete workflow, including source alignment, mathematical coverage, compression, operational methods, proof skeletons, layout, and verification, with examples and calibration links across all eight Part IA courses.

**Compress development, not results, hypotheses or decisive mechanisms.** A reference is a relatively detailed operational cheat sheet: it should let the learner find the right theorem, verify its assumptions, apply it to a problem, and reconstruct its essential argument. It is neither a formula list nor a second permanent notebook.

Use the latest permanent notes as the baseline, audit whole-course coverage against the primary lecture notes, and preserve useful personal additions. Reconstruct the mathematical inventory for a thorough rewrite rather than merely reformatting the previous outline. Do not change the permanent notebook or study-progress tracker unless requested.

Maintain standalone sources in `outlines/<course-slug>.tex`; compile local reading copies in `outlines/build/` for verification. Follow the reference family's compact layout, rather than imposing the permanent-note preamble. Apply the [reference-specific verification and publication checklist](COURSE_REFERENCE_GUIDE.md#13-verification-publication-and-acceptance).

## Applying the workflow by subject

- **Differential Equations:** denote the exact perturbation by $\varepsilon$ and the solution of its linearized equation by $\tilde{\varepsilon}$ (including vector-valued and discrete perturbations where appropriate). Use this convention consistently, with matching initial data; distinguish exact equations from linearized approximations. In Chapter 1, use explicit partial-derivative notation rather than subscript shorthand; retain ordinary single-variable prime notation.

- **Topology and Analysis on Manifolds:** build foundations incrementally,
  following the text closely. Preserve exact statements, theorem dependencies,
  proofs, and reasoning exposed by exercises. Use the Analysis numbering and
  label conventions below.
- **Cornell ML:** use the professor's notes for baseline coverage. Add concise
  derivations and insights where needed without rewriting adequate explanations.
- **Toronto deep learning:** retain essential definitions, equations, losses,
  and derivations compactly and systematically. Explain important hidden steps
  without repetitive motivation. Course notes may later be synthesized into
  the broader concept-based AI reference.

These apply one standard of rigor. Keep authoritative general results in their
natural subject, using concise references or local recaps in applied notes.

## Repository conventions

Add subjects when requested. Use the shared preamble and one main document per permanent subject PDF. Standalone course references use their own established compact layout; see §4.
Mark unresolved mathematics with `\todo{...}` rather than asserting a result.
Never invent exercise numbers, source attributions, or completed review history.
Distinguish illustrative content from the owner's demonstrated knowledge.

Keep one knowledge base with separate subject PDFs and concept-based chapters.
Use broad subject directories (for example, `analysis/`), with shared styling
in `preamble.tex`. Cross-subject references should name the subject and concept
in plain text; include short local recaps only when needed. Prefix new analysis
labels with `ana:` to keep future combined compilation possible. Reuse chapter
sources if a master PDF is requested later; do not add that build now.

Use our own organization and indexing for course-based notes, including
Cambridge lecture-note revisions. Do not copy the lecturer's definition,
lemma, proposition, theorem, or example numbers into statement titles or
labels (e.g., `Definition 1` or `Example 7` from Naylor). Use descriptive
names and local references instead; follow the repository's own numbering
conventions where applicable. This does not change the source numbering of
example-sheet or exam questions when identifying those questions.

Textbook-based study is the exception: when working through a textbook such
as Zorich or Munkres, preserve the textbook's actual result numbering and
add corresponding reference labels when available. Never invent source
numbers. Unnumbered or supplementary results can be referred to by name.

In Analysis, identify results by their Munkres theorem, lemma, or corollary
numbers, not by the surrounding section numbers. Label a result with a known
book number using `\munkreslabel{12.2}{ana:thm:fubini}` and refer to it with
`Theorem~\ref{ana:thm:fubini}`. The upstream statement environments are
unnumbered, so a bare `\label` would inherit the last section number.
Refer to results without an established book number by name; never invent one.

For permanent notes, match Dexter Chua's Analysis I formatting. Preserve the unmodified header in
`vendor/cam-notes/header.tex`, A4 article defaults, and upstream environments
(`defi`, `thm`, `prop`, `lemma`, `cor`, `eg`, `remark`). Put personal helpers
and accurate metadata in `preamble.tex`. Retain the reference's default A4
article margins and 10-point Computer Modern; do not add a geometry override
or enlarge the text area. Do not override fonts, statement styles, running
headers, or section page breaks.

Follow textbook notation when practical (e.g., use `t` in the partial-derivative
limit). Assume readers know Einstein summation: use repeated-index notation
without routinely explaining the summation convention.

Build changed subjects with `make <subject>` when a TeX distribution is present.
Use the resulting local PDF for verification. Commit sources only (including
necessary source figures and assets), never generated reading PDFs or auxiliary
files. Do not refresh existing historical copies in `published/`. Avoid adding
infrastructure that makes everyday studying harder.

## Editing and synchronization

Repository: [`ec1971/math-notes`](https://github.com/ec1971/math-notes).

1. Read the latest relevant files before editing; do not rely on stale copies
   or assume that an earlier suggestion was implemented.
2. Locate the right section and preserve existing material, formatting, and
   intervening edits. Make the smallest coherent revision rather than adding
   a second, overlapping explanation. Update labels, references, chapter entry
   points, and related remarks as needed.
3. Apply the [handbook's verification and acceptance checks](PERMANENT_NOTES_GUIDE.md#12-verification-publication-and-acceptance) to permanent notes. Apply the [course-reference checks](COURSE_REFERENCE_GUIDE.md#13-verification-publication-and-acceptance) to standalone outlines. Build changed subjects or references as appropriate; explicitly report when compilation has not been verified.
4. Always commit after requested tex/PDF-notebook edits and the relevant
   verification/build. Commit only the source changes, not generated PDFs or
   auxiliary files. Include related py-notebook progress in the same commit
   when appropriate. Py-only learning edits do not require a separate commit;
   they may remain in the working tree until the next tex/PDF update.
   Commit requested repository-instruction changes as well. Always push
   commits to the existing remote branch (normally `main`) after committing;
   the owner has authorized this without further confirmation. Py-only edits
   still do not require a commit, but any commit made must also be pushed.
   Preserve unrelated concurrent edits and never force-push. Report any push
   failure; do not describe unpushed work as synchronized.
5. Briefly report what changed, where, and any unresolved issue. Link to the
   updated file or commit when helpful.

Success means the learner understands the argument independently and the
repository preserves the essential mathematics without becoming a transcript.
