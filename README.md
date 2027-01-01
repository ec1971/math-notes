# Mathematics learning notes

This repository documents my long-term independent study of mathematics, with an emphasis on proof-based learning and problem solving. I only recently began consolidating my notes in Git; the repository brings together material from earlier study as well as my current work.

The notes are personal learning materials, not official course materials.

> **Work in progress.** I prepare first-draft notes ahead of my actual study — a preliminary or “shadow” pass through the syllabus, often with AI assistance. All eight Part IA notebooks have been prepared this way. A finished draft is a reference for learning, not evidence that I have already studied or completed the course.

## Note-taking philosophy

**[Permanent Notes Editorial Handbook](PERMANENT_NOTES_GUIDE.md)** — a detailed account of how I approach mathematical note-taking, developed through the preparation and revision of all eight Part IA notebooks.

> **Compress exposition, not mathematical substance.**

I want my notes to preserve the essential mathematics: precise definitions and hypotheses, the decisive ideas in proofs, meaningful intermediate calculations, and examples that illuminate the theory. The aim is a rigorous, economical reference from which I can reconstruct the reasoning independently months later — neither a lecture transcript nor a formula sheet. I expand explanations where understanding depends on them and compress routine material.

The handbook sets out the principles, writing process and quality standards behind these notes, with concrete examples across all eight courses. It also describes how I preserve insights from independent problem solving and revise the notes as my understanding develops. This is the editorial standard I use when collaborating with AI on the notebook.

**[Course Reference Editorial Handbook](COURSE_REFERENCE_GUIDE.md)** — the companion guide for creating the shorter, operational course references linked in the tracker below. These preserve the course's essential results and their hypotheses, explain when and how to use them, and retain the decisive ideas needed to reconstruct important arguments. The guide includes a complete production workflow and concrete examples from all eight Part IA references.

## Cambridge Mathematical Tripos — study tracker

I am working through the Cambridge curriculum independently, with an initial reading pass extending into Part IB. My current focus is working through Part IA systematically: reading closely, reconstructing proofs, solving problems independently, and refining the prepared notes as my understanding develops.

The tables distinguish **note preparation** from **actual study progress**. The small, incremental updates made during daily study are recorded in the [commit history](https://github.com/ec1971/math-notes/commits/main/); these, rather than bulk preparatory commits, are a better record of my ongoing learning.

- [x] Part IA: preparatory (shadow-pass) notes drafted for all eight courses
- [ ] Part IA: active learning, review and independent problem solving — in progress
- [ ] Part IB: first reading pass and note consolidation — in progress
- [ ] Part II: future study

### Prepared note coverage (not study completion)

*Last updated: 23 December 2026*

| Part | Term | Prepared note coverage |
| --- | --- | --- |
| IA | Michaelmas | `██████████` 100% |
| IA | Lent | `██████████` 100% |
| **IA overall** | **8 core courses** | `██████████` 100% |
| IB | Michaelmas | `██░░░░░░░░` ~24% |
| IB | Lent | `█░░░░░░░░░` ~8% |
| IB | Easter | `░░░░░░░░░░` 0% |
| **IB overall** | **16 lecture courses** | `█░░░░░░░░░` ~11% |

Coverage measures the breadth of the prepared notes, **not** the proportion of material personally studied or mastered. For IA, 100% means the initial chapter set spans the course; it does not mean the course has been learned or completed. IB percentages are rough estimates based on existing notes, including relevant earlier textbook study; term and part totals are simple averages across courses. 0% means no course-specific coverage is tracked yet, not necessarily no prior knowledge. See the [official curriculum and syllabus](https://www.maths.cam.ac.uk/undergrad/files/schedules.pdf) and [lecture lists](https://www.maths.cam.ac.uk/undergrad/lecturelists).

### Part IA — foundations

#### Michaelmas — active study in progress (4/4 drafts prepared)

| Subject | Prepared notes | Actual study (current pass) | Source | Outline |
| --- | --- | --- | --- | --- |
| Numbers and Sets | `██████████` 100% | In progress | [TeX](numbers-and-sets/main.tex) | [TeX](outlines/numbers-and-sets.tex) |
| Differential Equations | `██████████` 100% | In progress | [TeX](differential-equations/main.tex) | [TeX](outlines/differential-equations.tex) |
| Vectors and Matrices | `██████████` 100% | In progress | [TeX](vectors-and-matrices/main.tex) | [TeX](outlines/vectors-and-matrices.tex) |
| Groups | `██████████` 100% | In progress | [TeX](groups/main.tex) | [TeX](outlines/groups.tex) |

**[Vector & Matrix Review](vectors-and-matrices-review/main.tex)** — a separate notebook for handwritten revision notes. Build it with `make vectors-and-matrices-review`.

**[Differential Equations Review](differential-equations-review/main.tex)** — a separate notebook for handwritten revision notes. Build it with `make differential-equations-review`.

#### Lent — prepared for the next study phase (4/4 drafts prepared)

| Subject | Prepared notes | Actual study (current pass) | Source | Outline |
| --- | --- | --- | --- | --- |
| Analysis I | `██████████` 100% | Pending | [TeX](analysis-ia/main.tex) | [TeX](outlines/analysis-ia.tex) |
| Probability | `██████████` 100% | Pending | [TeX](probability-ia/main.tex) | [TeX](outlines/probability-ia.tex) |
| Vector Calculus | `██████████` 100% | Pending | [TeX](vector-calculus/main.tex) | [TeX](outlines/vector-calculus.tex) |
| Dynamics and Relativity | `██████████` 100% | Pending | [TeX](dynamics-and-relativity/main.tex) | [TeX](outlines/dynamics-and-relativity.tex) |

### Part IB — first pass

<details>
<summary>Michaelmas · ████░░░░░░ ~38% note coverage</summary>

| Subject | Note coverage | Source |
| --- | --- | --- |
| Linear Algebra | `██████░░░░` ~60% | [TeX](linear-algebra/main.tex) |
| Analysis II | `██████████` 100% | [TeX](analysis-ii/main.tex) (Ch. 1–10 draft complete) · [Related analysis notes](analysis/main.tex) |
| Methods | `█░░░░░░░░░` ~10% | [TeX](method/main.tex) |
| Quantum Mechanics | `░░░░░░░░░░` 0% | — |
| Markov Chains | `██░░░░░░░░` ~20% | [TeX](markov-chains/main.tex) |

</details>

<details>
<summary>Lent · █░░░░░░░░░ ~8% note coverage</summary>

| Subject | Note coverage | Source |
| --- | --- | --- |
| Groups, Rings and Modules | `░░░░░░░░░░` 0% | — |
| Complex Analysis | `░░░░░░░░░░` 0% | — |
| Complex Methods | `░░░░░░░░░░` 0% | — |
| Topological Spaces | `██████░░░░` ~60% | [Related topology notes](topology/main.tex) |
| Electromagnetism | `░░░░░░░░░░` 0% | — |
| Fluid Dynamics | `░░░░░░░░░░` 0% | — |
| Numerical Analysis | `░░░░░░░░░░` 0% | — |
| Statistics | `░░░░░░░░░░` 0% | — |

</details>

<details>
<summary>Easter · ░░░░░░░░░░ 0% note coverage</summary>

| Subject | Note coverage | Source |
| --- | --- | --- |
| Variational Principles | `░░░░░░░░░░` 0% | — |
| Optimisation | `░░░░░░░░░░` 0% | — |
| Geometry | `░░░░░░░░░░` 0% | — |

</details>

Part IB offers optional lecture courses; this tracker is a map of the available subjects rather than a commitment to take them all. Computational projects are not included in the coverage figures.

## Beyond Cambridge

Textbook-based and supplementary course notes, listed roughly in order of how extensively they have been developed.

| Notes | Current scope |
| --- | --- |
| [AI and machine learning](ai/main.tex) | Supervised learning, statistical inference, classification, clustering, optimization, SVMs |
| [Analysis on manifolds](analysis/main.tex) | Multivariable differentiation, inverse and implicit function theorems, change of variables |
| [Topology](topology/main.tex) | Point-set foundations, connectedness, compactness |
| [Fourier series](fourier-analysis/main.tex) | Orthogonality, coefficients, convergence, expansions |
| [Measure theory — IMPA lectures](impa-measure-theory/main.tex) | Measurable sets, set functions, Carathéodory's theorem |
| [Neural networks and deep learning — Toronto](deep-learning-toronto/main.tex) | Regression, classification, multilayer perceptrons |
| [Measure theory — Tao](measure-theory/main.tex) | Preliminary material and measure reference |
| [Number theory](number-theory/main.tex) | Divisibility |
| [Probability — Shiryaev](probability/main.tex) | Preliminaries |
| [Putnam and Beyond](putnam/main.tex) | Problem collection; solutions pending |

**Supplementary Cambridge material:** [Calculus](calculus/main.tex) · [Part IA problem-solving notes](part-ia-problem-solving/main.tex). Linear Algebra, Markov Chains and Methods are linked in the tracker above.

## References and attribution

See [REFERENCES.md](REFERENCES.md) for a subject-by-subject source guide. The principal sources, source editions and problem identifiers are also recorded in the subject introductions, chapter comments and local citations where relevant.

These are personal study materials developed from textbooks, lecture notes, exercises, and independent mathematical reasoning, with AI assistance in discussion, drafting, revision and visualization. They are not a substitute for the original sources. Errors and omissions may remain.

Third-party sources and adapted material retain their original attribution and applicable terms; publication of this repository does not grant rights to third-party content. See the [formatting provenance](vendor/cam-notes/README.md).

## Build and read

Install a TeX distribution with `pdflatex` and `latexmk`, such as [MacTeX](https://www.tug.org/mactex/) on macOS. From the repository root:

```sh
make differential-equations  # build one subject
make outlines                # build the standalone course outlines
make                         # build all subjects and outlines
make pdfs                    # collect links to existing PDFs
make clean                   # remove auxiliary files; preserve PDFs
```

Compiled subject PDFs live in `<subject>/build/main.pdf`; standalone outlines in `outlines/build/`. The `pdfs/` directory collects links to both. The LaTeX sources are the authoritative version. Compile PDFs locally when needed; do not commit generated PDFs or build artifacts. Existing files in `published/` are historical snapshots and are no longer refreshed. Each subject has a `main.tex` entry point and chapter files; shared formatting lives in [preamble.tex](preamble.tex).

For collaboration and repository procedures, see [AGENTS.md](AGENTS.md). The [Permanent Notes Editorial Handbook](PERMANENT_NOTES_GUIDE.md) governs the mathematical exposition and quality of the permanent notes; the [Course Reference Editorial Handbook](COURSE_REFERENCE_GUIDE.md) governs the standalone operational references.
