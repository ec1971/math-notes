# AI and machine learning: study guide

The permanent reference is [`main.tex`](main.tex): **one PDF organized by
mathematical concept**, never by textbook, lecture, or blog post.
Cornell CS 4780 is the current **reading and discovery curriculum**, using
the Spring 2024 topic sequence with Fall 2018 notes and linked recordings.
The [Cornell tab in the learning roadmap](../LEARNING_ROADMAP.html#cornell)
combines these resources for self-study. Princeton's open notes and Bishop
provide supplementary explanations, with precise citations where used.
The course sequence does not determine the taxonomy of the notes.

## Course resources

- [Cornell CS 4780 — combined self-study schedule](../LEARNING_ROADMAP.html#cornell)
- [Cornell Spring 2024 schedule and materials](https://www.cs.cornell.edu/courses/cs4780/2024sp/#Schedule)
- [Cornell Fall 2018 course and linked recordings](https://www.cs.cornell.edu/courses/cs4780/2018fa/)
- [Cornell Fall 2018 topic guide](https://www.cs.cornell.edu/courses/cs4780/2018fa/page18/)

Supplementary references:

- [Princeton open course notes / textbook](https://princeton-introml.github.io/) — Sanjeev Arora, Danqi Chen, Simon Park, and Dennis Jacob; the available edition was last updated in September 2024.
- [Chapter 1: Linear Regression — An Introduction (PDF)](https://princeton-introml.github.io/files/ch1.pdf)
- [Princeton COS 324 — Fall 2026 course website](https://princeton-cos324.github.io/), [syllabus](https://princeton-cos324.github.io/syllabus.html), and [reading schedule](https://docs.google.com/document/d/e/2PACX-1vRp9XSI7CUByyheAgD-nsQjMTuWEY0rGUo51vdQ02g-vb-FZ9Qdyn8lFCSc0hxHZMO6EslYgROIgs38/pub#h.dst9bg1scdqw), as additional reading leads.
- Christopher M. Bishop and Hugh Bishop, *Deep Learning: Foundations and Concepts* (2024), for complementary mathematical explanations when useful.

**Source/version distinction:** The Cornell resources come from different
course offerings. Use the combined schedule's topic matches rather than
assuming lecture numbers coincide. Historical dates identify source lectures,
not personal deadlines. Princeton's Fall 2026 course schedule and its 2024
open textbook are also distinct sources. Some assignment resources require
course enrollment.

## Concept-first study map

Use this growing map to **combine explanations, not accumulate sources**:

| Concept | Current permanent notes | Practice |
| --- | --- | --- |
| Supervised setup, feature representation, hypotheses, losses, ERM, generalization, uncertainty | [Introduction and preliminaries](chapters/01-introduction.tex) | [Exercise index](exercises/README.md) |
| Probability, conditional inference, Bayes' theorem | [Probability and inference](chapters/02-probability-and-inference.tex) | [Exercise index](exercises/README.md) |
| Linear models and least squares | [Intercept and slope derivation, degeneracy, projection geometry, numerical verification, and multiple-regression setup](chapters/03-linear-models.tex) | [Further exercises](exercises/README.md#linear-models-and-least-squares) |
| Optimization methods | Closed-form least-squares optimization is recorded; broader methods remain to be developed | [Exercise index](exercises/README.md) |
| Classification algorithms, deep learning, RL | Add as each concept is studied | [Exercise index](exercises/README.md) |

For each topic, use the Cornell material as a guide and **select** other resources
(such as a course-assigned web article, a blog post, Bishop, or a research
paper) only when they add a missing explanation or a useful perspective.
Record durable insights once, in the concept chapter; cite each verified
source near the relevant claim. The external readings do not dictate the
order or names of chapters.

## Exercise strategy

Use the Cornell schedule and available practice materials alongside an
[exercise index by concept](exercises/README.md), drawing on Princeton's
archived 2019 assignments, Berkeley CS189, Stanford CS229, and textbook
problems. Favor a small number of substantial derivations, examples or
counterexamples, and optional numerical experiments. Attempt problems
before viewing posted solutions; never mark one solved until verified.

## Working method

1. Follow the public curriculum as a reading guide; use the concept-based
   exercise index for practice; ignore
   semester deadlines for self-study.
2. Discuss definitions, derivations, examples, and questions *before* writing
   polished notes. Fill in missing mathematics as needed rather than
   treating terse textbook passages as self-evident.
3. Do selected written problems and small implementations to test
   understanding. Record attempts and unanswered questions in
   [`scratch.md`](scratch.md); do not mark work complete prematurely.
4. Integrate durable ideas into **existing concept chapters** of
   [`main.tex`](main.tex), or create a new concept chapter when warranted.
   Cite the exact sources near the relevant mathematics. Reuse the existing
   probability chapter rather than duplicating it.
5. Keep code/experiments separate from the single LaTeX reference, linked
   when a result is reproducible and instructive.

## Recorded material and open practice

The notes contain the supervised-learning framework, probability rules and
Bayes' theorem, and the simple least-squares derivation, including equal-input
degeneracy, projection geometry, and a worked numerical example. Multiple
linear regression currently has a model and loss formulation; its full
solution remains to be developed. These descriptions concern the written
exposition, not independent recall or completed coursework.

- [ ] Reconstruct the intercept and slope derivation without consulting the
      notes, including the equal-input case.
- [ ] Explain the distinction between minimizing empirical risk and
      controlling population risk.
- [ ] Continue from the multiple-regression setup to its matrix solution.
- [ ] Compare a small implementation against the analytical calculation
      when useful; no completed coding experiment is recorded here.

Keep specific unresolved questions in [`scratch.md`](scratch.md).
