# Editing these notes

Always use the owner's full name, Jingchao Liu, in author metadata and credits.

This repository curates the owner's understanding, including insights from
exercises. Preserve a coherent exposition and write precise mathematical
statements with explicit hypotheses. Keep useful counterexamples and the
nontrivial steps needed to reconstruct proofs.

Start with topology. Add subjects when requested. Use the shared preamble and
one root-level subject document per PDF. Keep quick capture in `scratch.md`.
Mark unresolved mathematics with `\todo{...}` rather than asserting a result.
Never invent exercise numbers, source attributions, or completed review history.
Distinguish illustrative content from the owner's demonstrated knowledge.

Match Dexter Chua's Analysis I formatting. Preserve the unmodified header in
`vendor/cam-notes/header.tex`, A4 article defaults, and upstream environments
(`defi`, `thm`, `prop`, `lemma`, `cor`, `eg`, `remark`). Put personal helpers
and accurate metadata in `preamble.tex`. Use the owner's preferred 25 mm
margins on all four sides via the shared preamble, including headers and
footers in the layout. Do not override fonts, statement styles, running
headers, or section page breaks.

Build changed subjects with `make <subject>` when a TeX distribution is present.
Do not commit generated PDFs or auxiliary files. Avoid adding infrastructure
that makes everyday studying harder.
