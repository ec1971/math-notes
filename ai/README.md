# AI and machine learning: study guide

The permanent reference is [`main.tex`](main.tex): **one PDF organized by
mathematical concept**, never by textbook, lecture, or blog post.
Princeton COS 324 (Fall 2026) is the current **reading and discovery
curriculum**, not the taxonomy of the notes. Its curated blog posts, web
articles, and papers can be incorporated alongside textbook explanations,
with precise citations where each idea is used.

## Course resources

- [Princeton COS 324 — Fall 2026 course website](https://princeton-cos324.github.io/)
- [Official syllabus](https://princeton-cos324.github.io/syllabus.html)
- [Fall 2026 reading schedule (published Google Doc)](https://docs.google.com/document/d/e/2PACX-1vRp9XSI7CUByyheAgD-nsQjMTuWEY0rGUo51vdQ02g-vb-FZ9Qdyn8lFCSc0hxHZMO6EslYgROIgs38/pub#h.dst9bg1scdqw)
- [Open course notes / textbook](https://princeton-introml.github.io/) — authored by Sanjeev Arora, Danqi Chen, Simon Park, and Dennis Jacob; the available edition was last updated in September 2024.
- [Chapter 1: Linear Regression — An Introduction (PDF)](https://princeton-introml.github.io/files/ch1.pdf)
- Christopher M. Bishop and Hugh Bishop, *Deep Learning: Foundations and Concepts* (2024), for complementary mathematical explanations when useful.

**Source/version distinction:** The currently published COS 324 schedule is
for Fall 2026, but the freely available complete course notes were updated in
2024. Check the live schedule for assigned readings; do not assume the textbook
chapters coincide exactly with every week of the current course. Some course
materials require Princeton enrollment.

## Concept-first study map

Use this growing map to **combine explanations, not accumulate sources**:

| Concept | Current permanent notes | Practice |
| --- | --- | --- |
| Problem setup, uncertainty, model assumptions | [Introduction and preliminaries](chapters/01-introduction.tex) | [Exercise index](exercises/README.md) |
| Probability, conditional inference, Bayes' theorem | [Probability and inference](chapters/02-probability-and-inference.tex) | [Exercise index](exercises/README.md) |
| Linear models and least squares | [Linear models: sample means and the fixed-slope optimal intercept](chapters/03-linear-models.tex) | [Further exercises](exercises/README.md#linear-models-and-least-squares) |
| Optimization and training | Add when ideas are understood | [Exercise index](exercises/README.md) |
| Classification, representation, deep learning, RL | Add as each concept is studied | [Exercise index](exercises/README.md) |

For each topic, read the Princeton material and **select** other resources
(such as a course-assigned web article, a blog post, Bishop, or a research
paper) only when they add a missing explanation or a useful perspective.
Record durable insights once, in the concept chapter; cite each verified
source near the relevant claim. The external readings do not dictate the
order or names of chapters.

## Exercise strategy

Princeton's public textbook includes some embedded problems, but the Fall
2026 class assignments are largely behind student systems. Keep an
[exercise index by concept](exercises/README.md) drawing on Princeton's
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

## Starting point (planned, not completed)

- [ ] Read Chapter 1, Section 1.1: the height–weight regression example,
      prediction model, residual, and mean squared error.
- [ ] Explain why minimizing empirical squared loss *fits* a model but does
      not by itself establish performance on new observations.
- [ ] Attempt Problem 1.1.3: derive the optimal intercept and slope using
      calculus, including what happens when all inputs coincide.
- [ ] Understand the multivariate/vector form and the role of an intercept
      feature; compare with a small implementation if useful.
- [ ] Distill any lasting insights into a concept chapter on linear models
      after working through the mathematics together.

The checkboxes track prospective work, not coursework submitted or completed.
