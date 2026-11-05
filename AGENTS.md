# Editing these notes

Always use the owner's full name, Jingchao Liu, in author metadata and credits.

## Guiding principle

Build a rigorous, compact mathematics reference that preserves both the
subject's logical structure and Jingchao Liu's developing understanding.
Synthesize authoritative sources with personal insights so the notes explain
what is true, why it is true, and how one might discover the argument.

1. **Anchor the mathematics in reliable sources.** Preserve precise definitions,
   hypotheses, conclusions, and the essential structure of proofs. Keep source
   references accurate.
   Do not append routine source citations after every definition or theorem;
   use explicit attributions only when genuinely needed (e.g., distinctive
   external arguments, nonstandard material, or ambiguous provenance).
2. **Preserve personal understanding.** Retain useful questions, intuitions,
   alternative arguments, counterexamples, and connections. A question that
   exposes a logical gap may be as valuable as its answer.
3. **Synthesize into a coherent exposition.** Organize by mathematical concept,
   combining sources and personal observations rather than transcribing either.
4. **Explain the mechanism.** Include the nontrivial steps that make an argument
   reconstructible: why a construction helps, where an assumption enters, and
   how local observations establish the full conclusion.
5. **Be compact without hiding difficulty.** Remove repetition and conversational
   scaffolding; keep the details needed to understand and recover the mathematics.
6. **Distinguish knowledge from exploration.** Check reasoning, separate intuition
   from proof, and mark unresolved questions explicitly. Never imply mastery or
   completed review without evidence.

## Exposition style

Use the established topology notes and the exposition of Dexter Chua and
Munkres as the default prose models for every subject, as well as retaining
the shared LaTeX formatting. Dexter's pinned
[Analysis I source](https://github.com/ec1971/cam-notes/blob/0c1046b9244d84f65df513b14f22d26c51fd78b5/IA_L/analysis_i.tex)
is a concrete reference for the intended style.

- Write a connected mathematical narrative: precise statements, direct proofs,
  well-chosen examples, and short explanations of the ideas behind them.
  Lead reductions and arguments with their purpose or conclusion, then give
  the reasoning in its natural logical order.
- Let definitions, results, proofs, examples, and remarks provide the main
  structure. Use ordinary prose for transitions. Add paragraph headings or
  named proof steps only when they clarify a substantial argument; avoid
  fragmenting the exposition into repeated strategy previews, running
  commentary, or summaries of what the preceding equations already establish.
- Preserve the details needed to reconstruct a proof, including motivations,
  intermediate calculations, the role of hypotheses, and useful intuitions.
  Compactness means removing redundant phrasing, not compressing away the
  mathematical mechanism. A natural conversational sentence or question is
  welcome when it serves the argument; do not impose a uniformly formal tone.
- Treat handwritten notes, screenshots, drafts, and discussion as sources of
  mathematical content, not as prose templates. Retain their specific insights,
  questions, examples, alternative arguments, and caveats, while integrating
  them into the established exposition. Do not drop information merely to
  match a reference's brevity or turn a tentative idea into an established fact.
- Keep this style consistent across additions and revisions unless Jingchao Liu
  explicitly requests a departure. A request to incorporate handwritten notes
  does not by itself request a change of style.

## Repository conventions

Start with topology. Add subjects when requested. Use the shared preamble and
one root-level subject document per PDF. Keep quick capture in `scratch.md`.
Mark unresolved mathematics with `\todo{...}` rather than asserting a result.
Never invent exercise numbers, source attributions, or completed review history.
Distinguish illustrative content from the owner's demonstrated knowledge.

Keep one knowledge base with separate subject PDFs and concept-based chapters.
Use broad subject directories (for example, `analysis/`), with shared styling
in `preamble.tex`. Cross-subject references should name the subject and concept
in plain text; include short local recaps only when needed. Prefix new analysis
labels with `ana:` to keep future combined compilation possible. Reuse chapter
sources if a master PDF is requested later; do not add that build now.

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
Do not commit generated PDFs or auxiliary files. Avoid adding infrastructure
that makes everyday studying harder.

When requested edits are complete and verified, commit and push them to the
existing remote branch without asking for confirmation each time. Preserve
concurrent edits and never force-push. If pushing is blocked, report why.
