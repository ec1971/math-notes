# Math notes

A growing personal mathematics reference: precise statements, reconstructible
proofs, and the insights from exercises that would otherwise be easy to forget.

The workflow follows [this planning conversation](https://chatgpt.com/share/6acbb5dd-7030-83ea-b59a-941025ccad73):
LaTeX + VS Code + Git, one document per subject, starting with topology.
The initial topology material is a worked example of the format, not a record
of completed study. Revise it as your own understanding develops.

Formatting uses [Dexter Chua's actual shared header](vendor/cam-notes/README.md),
pinned and copied without changes: A4, 10-point Computer Modern, unnumbered
upright theorem environments, running headers, and a new page for each section.
The title block uses personal-study wording and accurate author/source metadata.
This matches the full A4 source of the linked Analysis I notes.

## Start here

Open this folder in VS Code and install the recommended **LaTeX Workshop**
extension. Install a TeX distribution providing `pdflatex` and `latexmk`
(on macOS, [MacTeX](https://www.tug.org/mactex/) provides both), then restart
VS Code so it sees the new executables.

```sh
make topology             # produces topology/build/main.pdf
make                     # builds every subject
make clean               # removes auxiliary files; preserves PDFs
```

In VS Code, open `topology/main.tex` and run **LaTeX Workshop: Build LaTeX
project**, then **View LaTeX PDF file**. Saving a source file rebuilds the PDF.
Chapter files include a root directive so they build the whole subject too.

## Daily workflow

1. **Morning: study.** Read and solve exercises normally. Capture only useful
   discoveries, questions, and source locations in `topology/scratch.md`.
2. **Afternoon: recall and synthesize.** Revisit material from a few days ago.
   Close the book, reconstruct the main ideas, then check the text for accuracy.
3. **Integrate.** Promote useful exercise results into propositions, examples,
   counterexamples, or remarks alongside the relevant theory. Keep routine
   calculations out of the exposition.
4. **Mark gaps.** Use `\todo{...}` for unresolved questions and return to hard
   proofs during a morning session. Commit a coherent increment.
5. **Review.** Answer the recall questions before looking at the proofs. Update
   the notes wherever you could not recover an argument independently.

Write complete hypotheses and conclusions. Preserve the nontrivial proof steps,
why assumptions matter, and reusable techniques. Add short source references
(book, section, exercise number when verified). Let the organization evolve
beyond the textbook's chapter order.

## Layout

```text
preamble.tex                Personal metadata and capture helpers
vendor/cam-notes/header.tex  Dexter Chua's unchanged formatting and notation
topology/main.tex           Subject entry point and contents
topology/chapters/           Coherent mathematical exposition
topology/scratch.md          Capture queue and review log
templates/chapter.tex       Prompts for a new chapter
templates/subject/          Starter for another subject
.vscode/                    Build recipe and writing snippets
Makefile                    Builds one PDF per subject
```

The seed chapters cover foundations, product versus uniform topology, and
quotient maps. Their recall questions illustrate how to review without rereading
the whole source. Detailed exercise solutions can live in a subject's
`exercises/` directory when needed; integrate their lasting insights into chapters.

## Add a subject or chapter

```sh
cp -R templates/subject analysis
# Set the title in analysis/main.tex and replace its starter chapter.
make analysis

cp templates/chapter.tex topology/chapters/04-connectedness.tex
# Add an \input{chapters/04-connectedness} line to topology/main.tex.
```

Subject directories must sit at the repository root. Keep the shared preamble
small; introduce notation only as it becomes useful. PDFs and build files are
ignored by Git; the LaTeX sources are the durable record.

Use Dexter's environment names (`defi`, `thm`, `prop`, `lemma`, `cor`, `eg`,
`remark`); the VS Code snippets insert these automatically. Preserve the
vendored header and put personal additions in `preamble.tex`.
