# Upstream formatting

`header.tex` is an unmodified copy of Dexter Chua's shared header, retrieved
from the owner's fork at commit `0c1046b9244d84f65df513b14f22d26c51fd78b5`.

- [Pinned header](https://github.com/ec1971/cam-notes/blob/0c1046b9244d84f65df513b14f22d26c51fd78b5/header.tex)
- [Analysis I reference](https://github.com/ec1971/cam-notes/blob/0c1046b9244d84f65df513b14f22d26c51fd78b5/IA_L/analysis_i.tex)
- [Original repository](https://github.com/dalcde/cam-notes)

The reference's `IA_L/header.tex` points to this shared header. Attribution
for the header belongs to Dexter Chua. The snapshot does not include a root
LICENSE file; this repository does not assign a new license to his header.

Our subject documents use the same `\documentclass[a4paper]{article}` as
Analysis I. `preamble.tex` loads this header and changes the title wording,
author, source, disclaimer, and PDF metadata for personal textbook notes.
It also adds `\source` and `\todo` helpers. Typography, page dimensions,
theorem styles, lists, running headers, and section page breaks come directly
from the upstream header.

Use upstream environment names: `defi`, `thm`, `prop`, `lemma`, `cor`, `eg`,
and `remark`. They are unnumbered with upright body text. Numbered variants
(`nthm`, `nlemma`, `nprop`, `ncor`) are available when explicitly needed.

This matches the full A4 source in the reference. Upstream also distributes
trimmed PDFs using `\ntrim`; that optional page geometry is not enabled here.
Identical PDF bytes or pagination across different content and TeX versions
are not implied. Keep this header unchanged when editing personal helpers.
