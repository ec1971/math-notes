# Mathematics and machine learning notes

This repository documents my long-term independent study of mathematics, with an emphasis on proof-based learning and problem solving. I only recently began consolidating my notes in Git; the repository brings together material from earlier study as well as my current work.

— Jingchao Liu

The emphasis is on understanding definitions and hypotheses, reconstructing proofs, solving problems independently, and connecting abstract ideas with calculation and visualization. The materials range from earlier study to current work and prepared reference chapters; their presence does not imply mastery or completion of a course. The notes are not official course materials.

## Start here

The Cambridge Mathematical Tripos Part IA materials form a structured undergraduate foundation for independent study.

| Subject | Learning notes | Course reference |
| --- | --- | --- |
| Numbers and Sets | [Notes](numbers-and-sets/main.tex) | [Outline](outlines/numbers-and-sets.tex) |
| Differential Equations | [Notes](differential-equations/main.tex) | [Outline](outlines/differential-equations.tex) |
| Vectors and Matrices | [Notes](vectors-and-matrices/main.tex) | [Outline](outlines/vectors-and-matrices.tex) |
| Groups | [Notes](groups/main.tex) | [Outline](outlines/groups.tex) |
| Analysis I | [Notes](analysis-ia/main.tex) | — |
| Probability | [Notes](probability-ia/main.tex) | — |
| Vector Calculus | [Notes](vector-calculus/main.tex) | — |
| Dynamics and Relativity | [Notes](dynamics-and-relativity/main.tex) | — |

The [problem-solving notebook](part-ia-problem-solving/main.tex) records selected worked arguments, techniques and reference formulas.

## Beyond the first-year curriculum

- **Analysis and topology:** [Topology](topology/main.tex), [Analysis on manifolds](analysis/main.tex), [Measure theory](measure-theory/main.tex), [IMPA measure theory lectures](impa-measure-theory/main.tex), [Fourier series](fourier-analysis/main.tex)
- **Algebra and number theory:** [Linear algebra](linear-algebra/main.tex), [Number theory](number-theory/main.tex)
- **Probability and applied mathematics:** [Probability](probability/main.tex), [Markov chains](markov-chains/main.tex), [Mathematical methods](method/main.tex), [Calculus](calculus/main.tex)
- **Machine learning:** [AI and machine learning](ai/main.tex), [Toronto neural networks and deep learning](deep-learning-toronto/main.tex)
- **Problem solving:** [Putnam and Beyond](putnam/main.tex) (in progress)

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
make clean                   # remove auxiliary files; preserve PDFs
```

Compiled subject PDFs live in `<subject>/build/main.pdf`; standalone outlines in `outlines/build/`. The `pdfs/` directory collects links to both. Generated PDFs are not committed. Each subject has a `main.tex` entry point and chapter files; shared formatting lives in [preamble.tex](preamble.tex).

The [study and editing conventions](AGENTS.md) document the workflow, including source checks, proof-based exposition, and distinguishing exploratory work from established results.
