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

Match Dexter Chua's Analysis I formatting. Preserve the unmodified header in
`vendor/cam-notes/header.tex`, A4 article defaults, and upstream environments
(`defi`, `thm`, `prop`, `lemma`, `cor`, `eg`, `remark`). Put personal helpers
and accurate metadata in `preamble.tex`. Use the owner's preferred 25 mm
margins on all four sides via the shared preamble, including headers and
footers in the layout. Do not override fonts, statement styles, running
headers, or section page breaks.

Follow textbook notation when practical (e.g., use `t` in the partial-derivative
limit). Assume readers know Einstein summation: use repeated-index notation
without routinely explaining the summation convention.

Build changed subjects with `make <subject>` when a TeX distribution is present.
Do not commit generated PDFs or auxiliary files. Avoid adding infrastructure
that makes everyday studying harder.
