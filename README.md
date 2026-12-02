# Math notes

Jingchao Liu's personal mathematics and machine-learning notes: definitions,
proofs, worked examples, and insights from exercises. These are working notes,
not a record of completed study.

## Subjects

- [Topology](topology/main.tex)
- [Analysis](analysis/main.tex)
- [Fourier series](fourier-analysis/main.tex) — following Georgi P. Tolstov
- [Linear algebra](linear-algebra/main.tex) — following Dexter Chua’s chapter structure; current study focuses on endomorphisms
- [Measure theory](measure-theory/main.tex) — following Terence Tao
- [IMPA measure theory lectures](impa-measure-theory/main.tex) — Claudio Landim's recordings with Hubert Lacoin's commentary
- [Probability](probability/main.tex)
- [Markov chains](markov-chains/main.tex) — Cambridge Part IB
- [Number theory](number-theory/main.tex)
- [Differential equations](differential-equations/main.tex) — Cambridge Part IA
- [Vectors and matrices](vectors-and-matrices/main.tex) — Cambridge Part IA, following Daniel Naylor
- [Part IA Problem Solving Notes](part-ia-problem-solving/main.tex) — selected problems to revisit, formula sheet, and general techniques
- [Putnam and Beyond](putnam/main.tex) — paused
- [AI and machine learning](ai/main.tex)
- [Toronto neural networks and deep learning](deep-learning-toronto/main.tex)

## Math progress

Open [the study journal](study-tracker/index.html) in a browser. It is a compact,
offline bullet journal styled after One Pager: gray-lilac background, white
panels, fine borders, and rose accents. The A5-width journal comes first, with
the Gantt timeline and daily-activity grid below it. Each date has one highlighted
line per subject, summarizing the mathematical topics worked on. Expand a line
for its linked commits. Days read chronologically within the selected week or
month; select a subject, week, or day in the charts to focus the journal.
Earlier editorial summaries remain available as expandable context.
No server or installation is needed. Recorded edits describe work, not mastery.
The [21-day study-cycle log](study-tracker/2026-11-16-21-day-cycle.md) remains a
separate, manually filled session record.

After committing study work, append new days and refresh the page:

```sh
python3 scripts/update-math-progress.py
```

The refresh updates [journal.json](study-tracker/journal.json) from Git history
using New York dates, adding each commit once. To record a personal reflection
or next step, edit the entry's `reflection` or `next` text. After reviewing a
day's work, add a `summaries` object mapping subject IDs to short topic summaries,
for example `"markov-chains": "Markov foundations & PageRank"`. Run the refresh
again to display these edits. Personal notes and reviewed summaries are preserved;
the script does not invent reflections or assessments. Without a reviewed
summary, it uses changed chapter names as topic labels. Git activity includes
Markov chains alongside the other mathematical subjects.

For a period review, gather the relevant commits and source paths (inclusive
New York dates):

```sh
python3 scripts/update-math-progress.py --draft --since 2026-11-16 --until 2026-11-24
```

The draft prints JSON to standard output and changes no files. Review the cited
diffs and current notes, then add selected summaries to
[study-tracker/milestones.json](study-tracker/milestones.json). Each entry has a
unique `id`, a subject directory name in `subject`, ISO `start`/`end` dates,
`title`, `summary`, evidence commit refs in `evidence`, note paths in `sources`,
and optional `question` and `origin`. Omit the draft's `commits` field. Run the
refresh command again to embed the summaries as journal context. It validates evidence ancestry
and source links before changing the page; it never writes to the notebooks.

Earlier math summaries were recovered from the deleted `LEARNING_ROADMAP.html`.
The old `scripts/update-roadmap-progress.py` used the same separation between
editorial summaries and automatic Git history. Unwritten summaries remain
explicitly marked; recent entries describe note contents, not assessed recall.

## Build and read

Install a TeX distribution with `pdflatex` and `latexmk`, such as
[MacTeX](https://www.tug.org/mactex/) on macOS. From the repository root:

```sh
make analysis                # build one subject; use any subject directory name
make measure-theory          # build the measure theory notebook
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
