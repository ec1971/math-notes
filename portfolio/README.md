# Jingchao Liu — mathematics and AI portfolio prototype

An employer-facing selection of mathematical study artifacts, with a separate
proposed empirical investigation. The prototype is built from material actually
present in this repository. It includes no invented employment history,
exercise completion, model runs, benchmark scores, or research contributions.

The editable static files live here and can be previewed locally using the
command below. A private Sites preview has been prepared but is not published:
the automatic approval review requires explicit approval to upload this
portfolio to the separate Sites source repository. The mathematics repository
remains the editable source of this prototype.

## The right amount of detail

Use three levels, so each visitor can choose how far to investigate:

| Level | What the visitor sees | Editorial budget |
| --- | --- | --- |
| Front page | A short positioning statement, three selected questions, and a concrete takeaway for each | Approximately 30 seconds to scan; roughly 60–100 words per featured case |
| Case study | Question, setup, mechanism, useful edge case, artifact status, and source links | Approximately 300–500 words, with two or three equations where useful |
| Technical evidence | Existing derivations and proofs; reproducible code and run records when available | Full detail belongs with the artifact, rather than on the front page |

The 30-second and three-minute labels describe intended reading depth, not
measured user behavior. The website's diagrams are illustrations, and its
sigmoid control directly evaluates a mathematical function.

## Why these cases

1. **Naive Bayes and logistic regression:** illustrates the distinction between
   a probability formula, modeling assumptions, and parameter estimation.
   Evidence: [Naive Bayes](../ai/chapters/09-naive-bayes.tex) and
   [logistic regression](../ai/chapters/10-logistic-regression.tex).
2. **Least squares and rank:** connects a formal derivation to geometry and an
   identifiable failure mode—non-unique coefficients with unique fitted values.
   Evidence: [linear regression](../ai/chapters/04-linear-regression.tex).
3. **Implicit functions:** uses the running five-variable example to make
   dimensions, selected columns, and the role of hypotheses concrete.
   Evidence: [implicit function theorem](../analysis/chapters/05-implicit-function-theorem.tex).

The source notebook remains available for breadth, but the front page does not
ask an employer to inspect every topic. Algebra's imported reading is credited
as an attributed reading-and-exercise companion. Standard mathematical results
are not presented as original research. The authorship note acknowledges
source material, personal annotations, and AI-assisted drafting and editing.

## What would strengthen the next version

Replace the proposed calibration block with an empirical case when there is
actual evidence to show. A compact case should link to:

- A runnable entry point and documented environment.
- The question, baseline, dataset, split protocol, and seeds.
- One principal result with uncertainty and an appropriate comparison.
- A diagnostic, failed attempt, or limitation that changes the interpretation.
- A short explanation of the implementation decisions Jingchao Liu can defend.

The [calibration syllabus](../ai/projects/calibration/syllabus.md) is currently
a plan. Its presence is not evidence of a completed paper review, reproduction,
or implementation. Broader professional experience can be added after checking
the exact roles, dates, responsibilities, and outcomes with Jingchao Liu.

## Use and maintenance

Open [index.html](index.html), or serve this directory:

```sh
python3 -m http.server 8765 --directory portfolio
```

The page has no package installation or build step. It includes a sigmoid
slider, three case-study dialogs, case-specific URLs, a copy-link action,
keyboard navigation, responsive layouts, and print styles. Use **Print / save
a brief** for an overview, or open a case before printing for technical detail.

Keep generated PDFs out of Git. Update source links and claims together when
the notes or experimental evidence change. The website prototype itself is
presentation work; it does not establish independent mathematical recall or
experimental research experience.
