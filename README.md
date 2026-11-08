# Math notes

Jingchao Liu's personal mathematics and machine-learning notes: definitions,
proofs, worked examples, and insights from exercises. These are working notes,
not a record of completed study.

## Subjects

- [Topology](topology/main.tex)
- [Analysis](analysis/main.tex)
- [Algebra](algebra/main.tex)
- [Number theory](number-theory/main.tex)
- [Statistics](statistics/main.tex)
- [Putnam and Beyond](putnam/main.tex)
- [AI and machine learning](ai/main.tex)
- [Toronto neural networks and deep learning](deep-learning-toronto/main.tex)

## Build and read

Install a TeX distribution with `pdflatex` and `latexmk`, such as
[MacTeX](https://www.tug.org/mactex/) on macOS. From the repository root:

```sh
make analysis                # build one subject; use any subject directory name
make deep-learning-toronto   # build the Toronto course notes
make                        # build all subjects
make pdfs                   # collect links to existing PDFs without rebuilding
make clean                  # remove auxiliary files; preserve PDFs
```

Built PDFs are available in `pdfs/` and in each subject's `build/main.pdf`.
PDFs and build files are generated locally and are not committed.

In VS Code, use **LaTeX Workshop** to build and preview a subject's `main.tex`.

## Organization and workflow

Each subject has a `main.tex` entry point and sources in `chapters/`.
Shared formatting lives in [preamble.tex](preamble.tex), using
[Dexter Chua's pinned header](vendor/cam-notes/README.md).
Templates for new subjects and chapters are in [templates/](templates/).

- [Study workflow](STUDY_WORKFLOW.md): reading, discussion, proof review, and note-taking.
- [Editing guidelines](AGENTS.md): mathematical exposition, formatting, and repository conventions.
