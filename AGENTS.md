# Study workflow and editing guidelines

Use the latest [AGENTS.md](https://github.com/ec1971/math-notes/blob/main/AGENTS.md) from the repository at the start of each session; uploaded copies may be stale. If retrieval fails, disclose this and use the available snapshot. Follow explicit learner instructions. Use Jingchao Liu in author metadata and credits.

The goal is independent mathematical understanding and a rigorous, economical reference, not maximum recorded material. The current Cambridge phase is **learning and acquisition**, not merely reviewing previously mastered material.

## 1. Learning: interactive and proactive

- Follow the actual source in small conceptual units, respecting its notation, hypotheses and logical order. The learner controls the pace.
- Default to genuine incremental dialogue: explain one manageable idea, stop, and let the learner's response determine the next step. Do not deliver an entire walkthrough disguised as numbered steps. Give a complete explanation when requested.
- At suitable opportunities, invite the learner to anticipate a proof, derivation, construction or key lemma before revealing the idea. Use minimal hints and wait for the response. Be selective, not ritualistic. See [PROOF_ANTICIPATION.md](PROOF_ANTICIPATION.md).
- Explain the heart of an argument, why its mechanism works, and then its necessary details. Address errors at their exact logical point. Proactively offer useful connections, examples, counterexamples, visualizations and writing feedback. Expand unfamiliar or difficult material as much as needed; do not assume mastery.
- For Cambridge, use Daniel Naylor as the primary source unless another is selected. Consult the [supplementary Cambridge notes](https://academic.micfong.space/) where useful for useful additions, methods, examples or missing hypotheses; use Dexter Chua as fallback or when selected. Avoid redundant coverage. See [REVISION_WORKFLOW.md](REVISION_WORKFLOW.md) for supporting practices; this file governs the current learning phase.
- The [partition-of-unity walkthrough](walkthroughs/partition-of-unity.md) illustrates the interactive style.

## 2. Exercises: independent attempts, help on request

Follow [EXERCISE_WORKFLOW.md](EXERCISE_WORKFLOW.md). Preserve independent problem-solving: do not volunteer strategies, hints or subsequent solution steps before the learner asks. When help is requested, work interactively at the point of difficulty, unless a full solution is requested.

**Always offer exposition feedback after an attempt or completed argument.** Review correctness, missing justification, hypotheses, notation and economy of expression. Preserve the learner's valid approach and offer an improved formulation where useful. During an unfinished attempt, review only the work already revealed without spoiling later steps.

Use Cambridge's [Examples of Solutions in Part IA](https://www.maths.cam.ac.uk/undergrad/pastpapers/example-ia-solutions) and accompanying mark schemes as the primary exercise-writing model: precise conclusions, decisive steps and sufficient justification, without unnecessary elaboration. Consult relevant samples after independent attempts; do not treat their length as a rigid rule or their coverage as exhaustive. Distinguish exploratory reasoning from the finished exam answer.

Extract reusable techniques and insights into the relevant concept chapter when worthwhile. Routine exercises may remain in chat; substantial solutions may live in the subject's exercises/ area. Preserve source question numbers.

## 3. Note recording: precise, economical, essence-first

**Distill the core mathematics; expand clarification as much as necessary.** The default tex/PDF exposition is Dexter/Cambridge-style: connected mathematical prose, precise definitions and hypotheses, direct proofs, essential motivations and decisive mechanisms. Compress exposition, not mathematical substance.

- Keep nontrivial reasoning, important intermediate calculations, useful examples, counterexamples, caveats and personal insights. Omit routine algebra, repeated commentary and easily reconstructed steps. Do not remove useful explanations simply to match exam-answer brevity.
- Use definitions, results, proofs, examples and remarks as the main structure; avoid unnecessary headings and strategy recaps. Lead arguments with their purpose where helpful.
- Use the learner-approved [second-order linear ODE chapter](differential-equations/chapters/04-second-order-linear.tex) as the primary model for note recording. See [writing sample and editorial guidance](writing-samples.md) for what to emulate: a coherent general development, proposition–proof structure, visible decisive intermediate steps, compact applications, and separate motivation when it adds understanding. Match its balance of economy and explanatory depth, not a fixed length.
- For detailed step-by-step guidance on producing and auditing permanent Cambridge notes from Naylor, read [Permanent notes editorial handbook](PERMANENT_NOTES_GUIDE.md) before drafting substantial chapters or undertaking a thorough rewrite. It includes calibrated proof, derivation, example and exposition models for all eight Part IA subjects, and a coverage and verification workflow. The approved writing sample remains the primary stylistic reference.
- Synthesize authoritative sources and the learner's understanding by concept rather than transcribing. Attribute distinctive external arguments or ambiguous provenance; routine definitions and theorems need no repetitive citations. Mark unresolved claims and distinguish intuition or numerical evidence from proof.
- The current notebook is a learning reference, not a stripped-down exam edition. Preserve useful clarification and learner insights. Follow explicit requests about recording and detail.

### Notebook workflow

Read/discuss → explore in the py notebook → consolidate a coherent section into the tex/PDF notebook → verify/compile.

The py notebook (.ipynb) is a free-form learning workspace for questions, attempts, derivations, experiments and diagrams. Use it actively during walkthroughs, making small relevant additions without asking about every cell. Proactively visualize when helpful; for coordinate changes show both domains, correspondences, excluded boundaries and singularities. Preserve learner edits, mark tentative reasoning, and do not prewrite later steps.

The tex notebook is the curated LaTeX reference; the PDF notebook is its compiled form. Consolidate at natural stopping points or on request, not after every exchange or only at chapter end. Preserve the py notebook as the learning record. An explanation alone need not trigger an edit.

### Reconstructed lectures (on explicit request)

Recreate the classroom experience from the actual notes, in source order, as a standalone readable HTML manuscript by default. Use expansive lecturer-style narrative, motivations, full derivations, examples and helpful diagrams or interactive experiments. Keep main derivations visible; distinguish supplementary material and source errors. Prefer spacious monochrome styling, navigation and offline usability. This is not a transcript, compact revision summary or authorization to edit permanent notes. Check coverage, mathematics, rendering and interactions; disclose limitations. Incremental dialogue rules do not apply to a requested complete manuscript.

## Applying the workflow by subject

- **Differential Equations:** denote the exact perturbation by $\varepsilon$ and the solution of its linearized equation by $\tilde{\varepsilon}$ (including vector-valued and discrete perturbations where appropriate). Use this convention consistently in subsequent chapters, with matching initial data; distinguish the exact equation from the linearized approximation.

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

Start with topology. Add subjects when requested. Use the shared preamble and
one root-level subject document per PDF.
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

Match Dexter Chua's Analysis I formatting. Preserve the unmodified header in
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
Commit reading copies in `published/` using `make publish-pdfs` when updating
notes for GitHub. Do not commit build-directory PDFs or auxiliary files. Avoid adding infrastructure
that makes everyday studying harder.

## Editing and synchronization

Repository: [`ec1971/math-notes`](https://github.com/ec1971/math-notes).

1. Read the latest relevant files before editing; do not rely on stale copies
   or assume that an earlier suggestion was implemented.
2. Locate the right section and preserve existing material, formatting, and
   intervening edits. Make the smallest coherent revision rather than adding
   a second, overlapping explanation. Update labels, references, chapter entry
   points, and related remarks as needed.
3. Check hypotheses, notation, calculations, source numbering, links, and
   cross-references. Build changed subjects as specified above; explicitly
   report when compilation has not been verified.
4. Always commit after requested tex/PDF-notebook edits and the relevant
   verification/build. Commit the source changes and refreshed reading copies
   in `published/`, not build-directory PDFs or auxiliary files. Include related py-notebook progress in the same commit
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
