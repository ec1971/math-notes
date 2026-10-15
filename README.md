# Math notes

A growing personal mathematics reference: precise statements, reconstructible
proofs, and the insights from exercises that would otherwise be easy to forget.

The workflow follows [this planning conversation](https://chatgpt.com/share/6acbb5dd-7030-83ea-b59a-941025ccad73):
LaTeX + VS Code + Git, one document per subject, starting with topology.
The subjects are topology (Munkres), algebra (Paolo Aluffi's *Algebra: Chapter 0*),
number theory (Ivan Niven, Herbert S. Zuckerman, and Hugh L. Montgomery's
*An Introduction to the Theory of Numbers*, fifth edition),
and problem solving (Răzvan Gelca and Titu Andreescu's
[*Putnam and Beyond*](https://link.springer.com/book/10.1007/978-0-387-68445-1)).
The algebra document starts with prompts for study. The Putnam document follows
the book's sections, boxing each problem's heading and statement with separate solution
and observations blocks. Solutions address the specific question; observations
capture reusable ideas for future synthesis.
Section 1.1 starts with Problems 1 and 2, awaiting solutions.
Topology covers Munkres Sections 12--29 in 11 concept chapters, ordered by
each concept's first appearance. Product topology, metric topology,
connectedness, and compactness each have a single chapter.
Existing notes cover bases, subspaces, closed sets, products, and connected
spaces; the remaining sections have study placeholders. Source references
retain the book's original section and theorem numbers.
Number theory starts with Section 1.2, Divisibility, through Theorem 1.1.

Formatting uses [Dexter Chua's actual shared header](vendor/cam-notes/README.md),
pinned and copied without changes: A4, 10-point Computer Modern, unnumbered
upright theorem environments, running headers, and a new page for each section.
The title block uses personal-study wording and accurate author/source metadata.
The typography follows the full A4 source of the linked Analysis I notes.
The shared preamble sets the owner's preferred 25 mm margins on all four sides,
with headers and footers included in the layout.

## Start here

Open this folder in VS Code and install the recommended **LaTeX Workshop**
extension. Install a TeX distribution providing `pdflatex` and `latexmk`
(on macOS, [MacTeX](https://www.tug.org/mactex/) provides both), then restart
VS Code so it sees the new executables.

```sh
make topology             # produces topology/build/main.pdf
make algebra              # produces algebra/build/main.pdf
make putnam               # produces putnam/build/main.pdf
make number-theory        # produces number-theory/build/main.pdf
make                     # builds every subject
make clean               # removes auxiliary files; preserves PDFs
```

In VS Code, open `topology/main.tex` and run **LaTeX Workshop: Build LaTeX
project**, then **View LaTeX PDF file**. Saving a source file rebuilds the PDF.
Chapter files include a root directive so they build the whole subject too.

## Daily workflow

Open `putnam/progress.html` in your browser for a single-page tracker of the
935 Putnam problems, with a link to `putnam/build/main.pdf` (build the PDF with
`make putnam`). A compact contribution-style graph shows one square per
problem, filled green when Done. Problems run left to right, 55 per row. Hover or focus a square to see its number;
click to toggle completion, with an Undo action for mistakes. Use Find problem
to highlight a number, or navigate the squares with arrow keys. The graph
scrolls horizontally on small screens. Problem 1 starts
marked Done based on its complete written solution in the current notes.
Progress is saved in that browser, separately from the LaTeX files; export
and import JSON backups to move it between browsers or preserve it. Status
changes do not happen automatically when you edit the notes.
Older saved progress and backups are converted automatically: written or
reviewed solutions become Done; other statuses become Not done.

Run `push` from this repository or any of its subdirectories to stage all
changes, commit with a summary of the subjects and supporting files changed,
and push to the branch's configured remote. Generated PDFs and build files
remain ignored. Use `push "Your commit message"` to supply a custom message.
If there are no changes, the command still pushes existing commits.
The script can also be run directly with `bash scripts/push.sh` from the root.

Run `pull` from this repository or any of its subdirectories to pull from the
branch's configured remote and then run `make` to build every subject. The pull
uses `--ff-only`; if Git cannot fast-forward or the pull fails, the build does
not run. The script can also be run directly with `bash scripts/pull.sh`.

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
algebra/                    Algebra: Chapter 0 notes, chapters, and scratch.md
number-theory/              Niven--Zuckerman--Montgomery notes and scratch.md
putnam/                     Putnam and Beyond notes, chapters, and scratch.md
templates/chapter.tex       Prompts for a new chapter
templates/subject/          Starter for another subject
.vscode/                    Build recipe and writing snippets
Makefile                    Builds one PDF per subject
```

Detailed exercise solutions can live in a subject's
`exercises/` directory when needed; integrate their lasting insights into chapters.

## Add a subject or chapter

```sh
cp -R templates/subject analysis
# Set the title in analysis/main.tex and replace its starter chapter.
make analysis

cp templates/chapter.tex topology/chapters/12-next-topic.tex
# Set the title and add \input{chapters/12-next-topic} to topology/main.tex.
```

Subject directories must sit at the repository root. Keep the shared preamble
small; introduce notation only as it becomes useful. PDFs and build files are
ignored by Git; the LaTeX sources are the durable record.

You can also preview `templates/subject/main.tex` directly in LaTeX Workshop;
its input paths work both in the template directory and in a new subject folder.

Use Dexter's environment names (`defi`, `thm`, `prop`, `lemma`, `cor`, `eg`,
`remark`); the VS Code snippets insert these automatically. Preserve the
vendored header and put personal additions in `preamble.tex`.
