# Math notes

A growing personal mathematics reference: precise statements, reconstructible
proofs, and the insights from exercises that would otherwise be easy to forget.

The [guiding principles in AGENTS.md](AGENTS.md#guiding-principle) define how
source material and personal insights become rigorous, compact notes.

Open [LEARNING_ROADMAP.html](LEARNING_ROADMAP.html) in your browser for the
learning queue and current AI focus. Edit cards as your direction changes;
browser edits can be exported and imported as JSON backups. In the Cornell
schedule, check a topic to mark it complete and uncheck it to revisit. Completion
marks are saved in this browser and included in those backups.
The adjacent Stanford schedule tab preserves STATS 315a's Winter 2026 topics,
course dates, and reading links from the saved syllabus. Its 18 lectures can
also be marked complete, with marks saved in the browser and roadmap backups.
The Progress tab shows reviewed milestones from Git history, with direct note
links, optional recall questions, and subject/month filters. Compact Gantt-style
bars show dated commit spans by subject. These spans do not measure study
hours or continuous activity. A daily card grid shows compact idea titles with
expandable details, and a separate timeline summarizes progress in one card
per day. It opens on the
latest 30 days of curated material. PDF links use local builds; the source-section
links remain available on GitHub. Refresh its offline history with
`python3 scripts/update-roadmap-progress.py`; the script contains the reviewed
summaries, note locations, recall prompts, and explicit editorial coverage date.
Refreshing history does not add milestones or advance that review date. Repeated
commit messages are grouped with every distinct commit retained. Roadmap backups
contain browser edits, course completion marks, and transitions, while the Git
snapshot lives in the HTML.

The workflow follows [this planning conversation](https://chatgpt.com/share/6acbb5dd-7030-83ea-b59a-941025ccad73):
LaTeX + VS Code + Git, one document per subject, starting with topology.
The subjects are topology (Munkres), analysis (initially Munkres's
*Analysis on Manifolds*),
number theory (Ivan Niven, Herbert S. Zuckerman, and Hugh L. Montgomery's
*An Introduction to the Theory of Numbers*, fifth edition),
and problem solving (Răzvan Gelca and Titu Andreescu's
[*Putnam and Beyond*](https://link.springer.com/book/10.1007/978-0-387-68445-1)).
The analysis document develops norms, vector convergence, and multivariable
limits before differentiation. Derivative arguments refer back to these shared
foundations. The Putnam document follows
the book's sections, boxing each problem's heading and statement with separate solution
and observations blocks. Solutions address the specific question; observations
capture reusable ideas for future synthesis.
Section 1.1 starts with Problems 1 and 2, awaiting solutions.
The **AI and machine learning** notes in `ai/` combine multiple books, papers,
courses, and experiments into one concept-organized PDF. Bishop's *Deep
Learning: Foundations and Concepts* is the initial source, not the document's
organizing structure.
Cornell CS 4780 is the current course guide; Princeton's open notes and Bishop
provide supplementary explanations. The AI reference includes supervised
learning and empirical risk, probability and Bayes, and simple least-squares
derivations and geometry; multiple regression currently has its model and loss
formulation. These describe material in the notes, not completed coursework.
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
The shared preamble retains the reference's default A4 article margins and
text area, without a geometry override.

## Start here

Open this folder in VS Code and install the recommended **LaTeX Workshop**
extension. Install a TeX distribution providing `pdflatex` and `latexmk`
(on macOS, [MacTeX](https://www.tug.org/mactex/) provides both), then restart
VS Code so it sees the new executables.

```sh
make topology             # also available as pdfs/topology.pdf
make analysis             # also available as pdfs/analysis.pdf
make putnam               # also available as pdfs/putnam.pdf
make number-theory        # also available as pdfs/number-theory.pdf
make ai                   # also available as pdfs/ai.pdf (all AI/ML notes)
make ai-session-01        # calibration project handout, in ai/projects/calibration/build/
make                     # builds every subject
make pdfs                # links existing PDFs into pdfs/ without rebuilding
make clean               # removes auxiliary files; preserves PDFs
```

Open [`pdfs/`](pdfs/) to find all built subject PDFs in one place.
Each subject build creates a relative symlink named after the subject, such as
`pdfs/analysis.pdf`, pointing to `analysis/build/main.pdf`. The links always
show the current PDFs, including after LaTeX Workshop rebuilds them.
Run `make pdfs` to collect existing builds without compiling them again.
The folder and its links are generated locally and ignored by Git.

In VS Code, open `topology/main.tex` and run **LaTeX Workshop: Build LaTeX
project**, then **View LaTeX PDF file**. Saving a source file rebuilds the PDF.
Chapter files include a root directive so they build the whole subject too.

## Layout

```text
preamble.tex                Personal metadata and capture helpers
pdfs/                       Subject-named links to all built PDFs
vendor/cam-notes/header.tex  Dexter Chua's unchanged formatting and notation
topology/main.tex           Subject entry point and contents
topology/chapters/           Coherent mathematical exposition
topology/scratch.md          Capture queue and review log
analysis/                   Analysis notes, initially Analysis on Manifolds
number-theory/              Niven--Zuckerman--Montgomery notes and scratch.md
putnam/                     Putnam and Beyond notes, chapters, and scratch.md
ai/                         One AI/ML reference, organized by concept across sources
templates/chapter.tex       Prompts for a new chapter
templates/subject/          Starter for another subject
.vscode/                    Build recipe and writing snippets
Makefile                    Builds one PDF per subject
```

Detailed exercise solutions can live in a subject's
`exercises/` directory when needed; integrate their lasting insights into chapters.

## Add a subject or chapter

```sh
cp -R templates/subject new-subject
# Set the title in new-subject/main.tex and replace its starter chapter.
make new-subject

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

## Modular subjects and cross-references

Keep one knowledge base, with concept-based chapters and a standalone PDF per
major subject. Every subject uses `preamble.tex`; each `main.tex` contains its
own metadata and includes its chapter sources. All subjects produce
`build/main.pdf`, matching LaTeX Workshop's preview and SyncTeX paths.
Generated files remain ignored. Add `linear-algebra/` when study begins.
The `pdfs/` folder provides subject-named links to these same builds.

Within a subject, use ordinary labels and references. Across subjects, start
with a readable reference such as “See Topology, Compactness,” adding a short
recap when helpful. New analysis labels use the `ana:` prefix. External-label
imports and an optional master PDF can wait until needed; a master should reuse
the same chapter files rather than duplicate mathematical content.
