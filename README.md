# Math notes

Jingchao Liu's personal mathematics and machine-learning notes: definitions,
proofs, worked examples, and insights from exercises. These are working notes,
not a record of completed study.

## Subjects

- [Topology](topology/main.tex)
- [Analysis](analysis/main.tex)
- [Analysis I](analysis-ia/main.tex) — Cambridge Part IA, following Daniel Naylor
- [Fourier series](fourier-analysis/main.tex) — following Georgi P. Tolstov
- [Linear algebra](linear-algebra/main.tex) — following Dexter Chua’s chapter structure; current study focuses on endomorphisms
- [Measure theory](measure-theory/main.tex) — following Terence Tao
- [IMPA measure theory lectures](impa-measure-theory/main.tex) — Claudio Landim's recordings with Hubert Lacoin's commentary
- [Probability](probability/main.tex)
- [Part IA Probability](probability-ia/main.tex) — Cambridge Part IA, following Daniel Naylor
- [Markov chains](markov-chains/main.tex) — Cambridge Part IB
- [Number theory](number-theory/main.tex)
- [Calculus](calculus/main.tex) — calculus foundations and techniques, initially following Daniel Naylor
- [Differential equations](differential-equations/main.tex) — Cambridge Part IA
- [Groups](groups/main.tex) — Cambridge Part IA, following Daniel Naylor
- [Vectors and matrices](vectors-and-matrices/main.tex) — Cambridge Part IA, following Daniel Naylor
- [Vector calculus](vector-calculus/main.tex) — Cambridge Part IA, following Daniel Naylor
- [Dynamics and relativity](dynamics-and-relativity/main.tex) — Cambridge Part IA, following Daniel Naylor
- [Part IA Problem Solving Notes](part-ia-problem-solving/main.tex) — example-sheet revisit plan, formula sheet, and general techniques
- [Putnam and Beyond](putnam/main.tex) — paused
- [AI and machine learning](ai/main.tex)
- [Toronto neural networks and deep learning](deep-learning-toronto/main.tex)

## Course outlines

All standalone course outlines live in [`outlines/`](outlines/), separate from the learning notebooks.

- Differential Equations: [course outline](outlines/differential-equations.tex)
- Groups: [course outline](outlines/groups.tex)
- Numbers and Sets: [course outline](outlines/numbers-and-sets.tex)
- Vectors and Matrices: [course outline](outlines/vectors-and-matrices.tex)

## Build and read

Install a TeX distribution with `pdflatex` and `latexmk`, such as
[MacTeX](https://www.tug.org/mactex/) on macOS. From the repository root:

```sh
make analysis                # build one subject; use any subject directory name
make measure-theory          # build the measure theory notebook
make deep-learning-toronto   # build the Toronto course notes
make outlines                # build all course outlines and link their PDFs
make                         # build all subjects and course outlines
make pdfs                    # collect links to existing PDFs without rebuilding
make clean                   # remove auxiliary files; preserve PDFs
```

Open the `pdfs/` folder to find both types of document. For example,
`pdfs/differential-equations.pdf` is the learning notebook and
`pdfs/differential-equations-outline.pdf` is the course outline.
Subject PDFs are built in `<subject>/build/main.pdf`; outlines are built in
`outlines/build/<name>.pdf` and linked as `pdfs/<name>-outline.pdf`.
Run `make outlines` to create the outline PDFs after cloning or pulling.
PDFs and build files are generated locally and are not committed.

In VS Code, use **LaTeX Workshop** to build and preview a subject's `main.tex`.

## Organization and workflow

Each subject has a `main.tex` entry point and sources in `chapters/`.
Shared formatting lives in [preamble.tex](preamble.tex), using
[Dexter Chua's pinned header](vendor/cam-notes/README.md).
Templates for new subjects and chapters are in [templates/](templates/).

See [AGENTS.md](AGENTS.md) for the study workflow, mathematical exposition,
formatting, and repository conventions.

## Interactive notebooks

Linear algebra:

- [Endomorphisms and invariants](linear-algebra/notebooks/01-endomorphisms.ipynb)

Study notebooks live alongside each subject's chapters. Analysis notebooks:

- [Earlier sections: integration and partitions of unity](analysis/notebooks/01-change-of-variables.ipynb)
- [§17: The Change of Variables Theorem](analysis/notebooks/02-section-17-change-of-variables.ipynb)

Measure theory notebooks:

- [Elementary measure: prologue and walkthrough](measure-theory/notebooks/01-problem-of-measure.ipynb)
- [Jordan measure: outline and walkthrough](measure-theory/notebooks/02-jordan-measure.ipynb)

Open the notes, PDF preview, and notebook together in VS Code, or run:

```sh
./scripts/launch.sh
```

This opens JupyterLab at the math-notes root using the existing `math-viz`
Conda environment. Select the **Python (math-viz)** kernel. The terminal shortcut
`launch math-viz` also opens this workspace.

For a new machine, create the environment from `environment.yml` and register it:

```sh
conda env create -f environment.yml
conda run -n math-viz python -m ipykernel install --user --name math-viz --display-name "Python (math-viz)"
```

Generated notebook figures belong in `analysis/exports/` (ignored by Git).
The original [math-viz repository](https://github.com/ec1971/math-viz) is retained
as an archive of the notebook's earlier history; continue study work here.