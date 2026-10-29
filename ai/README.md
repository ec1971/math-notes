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

| Chapter | Current permanent notes | Practice |
| --- | --- | --- |
| 1. Supervised learning and evaluation | [Sampling assumptions, feature representations, hypothesis classes, training and prediction, validation/testing, and held-out risk estimation](chapters/01-supervised-learning.tex) | [Source-linked exercises and explicit supplements at the relevant concepts](exercises/README.md#supervised-learning-and-evaluation) |
| 2. Probability and statistical inference | [Probability rules, conditional expectation, covariance, independence, empirical distributions, MLE, smoothing, Bayesian updating, MAP, and posterior prediction](chapters/02-probability-and-inference.tex) | [Probability practice](exercises/README.md#probability-inference-and-estimation) |
| 3. Decision theory and learning objectives | [The known-distribution benchmark, loss and risk, optimal squared-loss prediction, Bayes classification, ERM, uncertainty, and generative/discriminative modeling](chapters/03-decision-theory.tex) | [Optimization and generalization](exercises/README.md#optimization-and-generalization) |
| 4. Linear regression | [Simple and multiple regression, normal equations, projection geometry, and worked examples](chapters/04-linear-regression.tex) | [Least-squares practice](exercises/README.md#linear-models-and-least-squares) |
| 5. Linear classification and the perceptron | [Hyperplanes and distances, thresholded scores, separability, bias augmentation, the algorithm, update geometry, and margin-based convergence](chapters/05-linear-classification.tex) | [Classification practice](exercises/README.md#classification-and-statistical-learning) |
| 6. Nearest neighbors | [Prediction and distance choices, asymptotic error, dimensionality, local structure, and prediction cost](chapters/06-nearest-neighbors.tex) | [Classification practice](exercises/README.md#classification-and-statistical-learning) |
| 7. Clustering and k-means | [Cluster objectives, pairwise/centroid equivalence, Lloyd's algorithm, and descent of its objective](chapters/07-clustering.tex) | Derivations in the chapter |
| 8. Principal component analysis | [Eigenvectors, changes of basis, rotated stretching, empirical covariance, and Gaussian motivation; the PCA objective and projection procedure remain to be developed](chapters/08-pca.tex) | Connections to probability and linear algebra |
| 9. Naive Bayes | [Empirical class and conditional counts, sparse exact matches, and the need for a feature model; the Naive Bayes factorization and classifier remain to be developed](chapters/09-naive-bayes.tex) | Connections to probability estimation and conditional independence |

The PDF develops the inference, matrix-regression, and perceptron arguments
in separate subsections.

General theory precedes the methods that use it. Hyperplane geometry lives
with linear classification; Bayes optimality lives in decision theory and
provides the benchmark for nearest-neighbor error. Broader optimization
methods, deep learning, and reinforcement learning can be added as studied.

For each topic, use the Cornell material as a guide and **select** other resources
(such as a course-assigned web article, a blog post, Bishop, or a research
paper) only when they add a missing explanation or a useful perspective.
Record durable insights once, in the concept chapter; cite each verified
source near the relevant claim. The external readings do not dictate the
order or names of chapters.

## Project-guided study

The [calibration project](projects/calibration/README.md) groups the project
overview, [detailed syllabus](projects/calibration/syllabus.md), and
[Session 1 handout](projects/calibration/session-01.tex). Build the handout
from the repository root with `make ai-session-01`. Its PDF is generated at
`ai/projects/calibration/build/session-01.pdf`, matching LaTeX Workshop's
preview path. The permanent reference remains organized by concept here.

## Exercise strategy

Use the Cornell schedule and available practice materials alongside an
[exercise index by concept](exercises/README.md), drawing on Princeton's
archived 2019 assignments, Berkeley CS189, Stanford CS229, and textbook
problems. Favor a small number of substantial derivations, examples or
counterexamples, and optional numerical experiments. Attempt problems
before viewing posted solutions; never mark one solved until verified.
Chapter 1 includes exercises at natural stopping points within the exposition,
covering each subsection. The PDF cites the selected Cornell and Caltech
homework questions, MIT notes, UML, and D2L beside the problems, and marks
adaptations and independent supplements explicitly. The exercise index
records exact identifiers and a source-coverage map for later chapters.
The No Free Lunch problem is marked as a challenge.
The [additional Cornell handouts](exercises/README.md#additional-cornell-handouts)
are indexed by concept with recommended, optional, and deferred problems and
source clarifications. They leave the current Chapter 1 exercise set intact.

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

The notes cover the learning and evaluation framework, probability and
conditional expectation, empirical estimation and Bayesian inference,
decision-theoretic risk and optimal prediction, simple and multiple least
squares, linear-classifier geometry, the perceptron update and convergence
argument, nearest neighbors, and k-means objective descent. The PCA chapter
currently develops its linear algebra and covariance foundations. The Naive
Bayes chapter develops empirical conditional counting and its limitations;
its feature-independence model and classifier remain to be written.
These descriptions concern the written exposition, not independent recall
or completed coursework.

- [ ] Reconstruct the intercept and slope derivation without consulting the
      notes, including the equal-input case.
- [ ] Explain the distinction between minimizing empirical risk and
      controlling population risk.
- [ ] Reconstruct the multiple-regression normal equations and the full-column-rank solution.
- [ ] Compare a small implementation against the analytical calculation
      when useful; no completed coding experiment is recorded here.

Keep specific unresolved questions in [`scratch.md`](scratch.md).
