# Mathematics and machine learning notes

This repository documents my long-term independent study of mathematics, with an emphasis on proof-based learning and problem solving. I only recently began consolidating my notes in Git; the repository brings together material from earlier study as well as my current work.

The emphasis is on understanding definitions and hypotheses, reconstructing proofs, solving problems independently, and connecting abstract ideas with calculation and visualization. The materials range from earlier study to current work and prepared reference chapters; their presence does not imply mastery or completion of a course. The notes are not official course materials.

## Start here

The Cambridge Mathematical Tripos Part IA materials form a structured undergraduate foundation for independent study.

| Subject | Learning notes | Course reference |
| --- | --- | --- |
| Numbers and Sets | [Notes](numbers-and-sets/main.tex) | [Outline](outlines/numbers-and-sets.tex) |
| Differential Equations | [Notes](differential-equations/main.tex) | [Outline](outlines/differential-equations.tex) |
| Vectors and Matrices | [Notes](vectors-and-matrices/main.tex) | [Outline](outlines/vectors-and-matrices.tex) |
| Groups | [Notes](groups/main.tex) | [Outline](outlines/groups.tex) |

## Read the notes

| Subject | PDF | LaTeX source |
| --- | --- | --- |
| AI and machine learning | [Read PDF](published/ai.pdf) | [Source](ai/main.tex) |
| Analysis on manifolds | [Read PDF](published/analysis.pdf) | [Source](analysis/main.tex) |
| Analysis I | [Read PDF](published/analysis-ia.pdf) | [Source](analysis-ia/main.tex) |
| Calculus | [Read PDF](published/calculus.pdf) | [Source](calculus/main.tex) |
| Toronto neural networks and deep learning | [Read PDF](published/deep-learning-toronto.pdf) | [Source](deep-learning-toronto/main.tex) |
| Differential equations | [Read PDF](published/differential-equations.pdf) | [Source](differential-equations/main.tex) |
| Dynamics and relativity | [Read PDF](published/dynamics-and-relativity.pdf) | [Source](dynamics-and-relativity/main.tex) |
| Fourier analysis | [Read PDF](published/fourier-analysis.pdf) | [Source](fourier-analysis/main.tex) |
| Groups | [Read PDF](published/groups.pdf) | [Source](groups/main.tex) |
| IMPA measure theory lectures | [Read PDF](published/impa-measure-theory.pdf) | [Source](impa-measure-theory/main.tex) |
| Linear algebra | [Read PDF](published/linear-algebra.pdf) | [Source](linear-algebra/main.tex) |
| Markov chains | [Read PDF](published/markov-chains.pdf) | [Source](markov-chains/main.tex) |
| Measure theory | [Read PDF](published/measure-theory.pdf) | [Source](measure-theory/main.tex) |
| Study methods | [Read PDF](published/method.pdf) | [Source](method/main.tex) |
| Number theory | [Read PDF](published/number-theory.pdf) | [Source](number-theory/main.tex) |
| Numbers and sets | [Read PDF](published/numbers-and-sets.pdf) | [Source](numbers-and-sets/main.tex) |
| Part ia problem solving | [Read PDF](published/part-ia-problem-solving.pdf) | [Source](part-ia-problem-solving/main.tex) |
| Probability | [Read PDF](published/probability.pdf) | [Source](probability/main.tex) |
| Part IA Probability | [Read PDF](published/probability-ia.pdf) | [Source](probability-ia/main.tex) |
| Putnam and Beyond | [Read PDF](published/putnam.pdf) | [Source](putnam/main.tex) |
| Topology | [Read PDF](published/topology.pdf) | [Source](topology/main.tex) |
| Vector calculus | [Read PDF](published/vector-calculus.pdf) | [Source](vector-calculus/main.tex) |
| Vectors and matrices | [Read PDF](published/vectors-and-matrices.pdf) | [Source](vectors-and-matrices/main.tex) |

### Course outlines

| Course | PDF | LaTeX source |
| --- | --- | --- |
| Differential Equations | [Read PDF](published/differential-equations-outline.pdf) | [Source](outlines/differential-equations.tex) |
| Groups | [Read PDF](published/groups-outline.pdf) | [Source](outlines/groups.tex) |
| Numbers And Sets | [Read PDF](published/numbers-and-sets-outline.pdf) | [Source](outlines/numbers-and-sets.tex) |
| Vectors And Matrices | [Read PDF](published/vectors-and-matrices-outline.pdf) | [Source](outlines/vectors-and-matrices.tex) |

## Beyond the first-year curriculum

- **Analysis and topology:** [Topology](topology/main.tex), [Analysis on manifolds](analysis/main.tex), [Measure theory](measure-theory/main.tex), [IMPA measure theory lectures](impa-measure-theory/main.tex), [Fourier series](fourier-analysis/main.tex)

## References and attribution

See [REFERENCES.md](REFERENCES.md) for a subject-by-subject source guide. The principal sources, source editions and problem identifiers are also recorded in the subject introductions, chapter comments and local citations where relevant.

These are personal study materials developed from textbooks, lecture notes, exercises, and independent mathematical reasoning, with AI assistance in discussion, drafting, revision and visualization. They are not a substitute for the original sources. Errors and omissions may remain.

Third-party sources and adapted material retain their original attribution and applicable terms; publication of this repository does not grant rights to third-party content. See the [formatting provenance](vendor/cam-notes/README.md).

## Build and read

Install a TeX distribution with `pdflatex` and `latexmk`, such as [MacTeX](https://www.tug.org/mactex/) on macOS. From the repository root:

```sh
make differential-equations  # build one subject
make outlines                # build the four standalone course outlines
make                         # build all subjects and outlines
make pdfs                    # collect links to existing PDFs
make publish-pdfs            # build and refresh the checked-in reading copies
make clean                   # remove auxiliary files; preserve PDFs
```

Compiled subject PDFs live in `<subject>/build/main.pdf`; standalone outlines in `outlines/build/`. The `pdfs/` directory collects links to both. Checked-in reading copies live in `published/` and are linked above. Refresh them with `make publish-pdfs` after editing the notes; build auxiliary files remain untracked. Each subject has a `main.tex` entry point and chapter files; shared formatting lives in [preamble.tex](preamble.tex).

The [study and editing conventions](AGENTS.md) document the workflow, including source checks, proof-based exposition, and distinguishing exploratory work from established results.
