# AI/ML exercises by concept

The permanent notes are the **single concept-organized PDF** from
[`../main.tex`](../main.tex). This file is only a lightweight index of
practice resources and candidate exercises, not a second set of course notes
or a record of completed work.

## Selection rule

Choose each exercise for the specific idea developed immediately before it.
Check both its conceptual purpose and its prerequisites: a shared topic name
is not enough. Prefer proofs, constructions, and counterexamples that deepen
the current concept. Do not make difficulty depend on introducing an unrelated
method inside the question. Keep worthwhile later problems in the pool until
the notes develop what they require.

For each new concept, choose practice that tests understanding rather than
homework completion for its own sake:

1. **Derive or prove:** work through a nontrivial identity, model property, or
   mathematical justification, carefully stating assumptions.
2. **Test with a concrete example:** calculate a small instance, find an edge
   case, or explain where an argument fails.
3. **Implement or experiment when useful:** implement the method on a small
   dataset, compare an analytical and numerical result, or investigate what
   happens when an assumption is changed.

One or two worthwhile exercises may be enough; not every concept needs code.
Try the problems before consulting solutions. Bring questions to discussion;
preserve reusable insights in the appropriate concept chapter, not a
course-specific writeup. Exercise sources and their original identifiers
should be cited accurately when chosen.

## Supervised learning and evaluation

Ten exercise blocks are embedded in
[Chapter 1](../chapters/01-supervised-learning.tex). Each tests an idea
introduced before its placement. The chapter assumes elementary probability
and counting, but its exercises do not require polynomial function spaces,
concentration inequalities, or general learning bounds. No solutions or
completed attempts are recorded.

Published assignments and extensions of published examples remain explicitly
attributed. Where no suitable published problem has been selected, an original
supplement is labelled as such; a related reading is not presented as its
exercise source. Source preference does not justify assigning a problem that
presupposes material the notes have not developed.

| Section | Current exercise | What it reinforces | Provenance |
| --- | --- | --- | --- |
| 1.1 | Problem formulation and sampling | Specify observations and label spaces; distinguish independence within a pair from independence between pairs. | Cornell Fall 2018 HW1, Problem 1.1, formulation part, p. 1; original sampling supplement. |
| 1.2 | Encoding documents and counting features | Compare count and binary vectors; distinguish dimension, document length, and sparsity; count distinguishable representations. | Original supplement. |
| 1.2 | When a representation preserves enough information | Prove exactly when labels can be recovered from features; use collisions to show impossibility; compare a representation with further processing. | Original supplement; revises the earlier information-loss problem without population-risk minimization. |
| 1.3 | Choosing a class and choosing a function | Compare affine and quadratic classes, identify hypotheses compatible with observations, and distinguish class restrictions from fitting. | Original supplement. |
| 1.3 | What observed labels leave undetermined | Count finite target completions and identify the need for assumptions beyond fitting observed labels. | Caltech, *Learning From Data*, [HW1, Question 6](https://work.caltech.edu/homework/hw1.pdf#page=4), p. 4; the published problem is linked rather than reproduced. |
| 1.4 | Perfect training predictions by memorization | Separate the training procedure from prediction; calculate training and fresh-draw errors for a fixed observed sample. | Extension of Cornell [Lecture 1, “Generalization”](https://www.cs.cornell.edu/courses/cs4780/2024sp/lectures/lecturenote01_MLsetup.html). |
| 1.5 | Selection and an untouched test set | Enumerate a small model-selection example; distinguish a winning validation score from an independent evaluation. | Original supplement; replaces the coin-concentration assignment with a two-observation calculation. |
| 1.6 | What makes a test average informative? | Distinguish unbiasedness from accuracy on one sample; isolate independence in convergence; interpret zero observed errors. | Original supplement. |
| 1.6 | Added data and the deployment distribution | Design splits for the intended task; compare sample proportions with deployment proportions and calculate corresponding risks. | Cornell Fall 2018 HW1, Problems 1.1–1.2, p. 1; risk comparisons and weighting are explicit extensions. |
| 1.6 | Splitting records or splitting patients | Quantify leakage from repeated records and design evaluation for new patients or future visits. | Original supplement, not part of Cornell HW1. |

### Retained problems for later selection

The [earlier exercise set](chapter1-deferred.tex) is preserved verbatim as a
TeX source archive, outside the compiled PDF. It includes the earlier forms
of retained problems as well as the deferred material. These are candidates,
not assignments at their proposed destinations; check the exposition and
prerequisites again before inserting them. The archive records no solutions.

| Earlier problem or extension | Proposed setting | Reason to defer |
| --- | --- | --- |
| Constructing polynomial features | Feature transformations and linear hypothesis spaces, after polynomial features are developed | Coordinate counts, duplicate constants, interactions, and dimensions of function spaces go beyond the encodings in §1.2. The MIT 6.390 [§5.2.1](https://introml.mit.edu/notes/feature_representation.html#polynomial-basis) Percy Eptron question is the original source; comparisons of function spaces are extensions. |
| Minimum error after discarding information | Decision theory, after finite-domain classification risk | The recoverability criterion remains in §1.2, but minimization of weighted classification error needs its own development. |
| XOR and a nonlinear feature map | Linear classification, after thresholded affine rules | The MIT §5.2.1 XOR example and its proof extensions fit linear separability more directly than the introductory class definition. |
| General unseen-label lower bound | Learning theory, after random target functions and averaging arguments | Retain the extension adapted from UML §5.1, proof of Theorem 5.1; Chapter 1 keeps the finite Caltech question. |
| Expected memorizer error across training samples | Generalization bounds or further probability practice | The fixed-sample training/fresh-error comparison remains in §1.4; repeated-sample averaging is deferred. |
| Polynomial matching construction | Overfitting with polynomial models | UML §2.4, Exercise 1 is retained as published practice, after the necessary polynomial construction is available. |
| Coin-selection experiment | Concentration and multiple comparisons | Caltech [HW2, Questions 1–2](https://work.caltech.edu/homework/hw2.pdf#page=2) develops concentration under selection; Chapter 1 now uses direct enumeration without introducing a tail bound. |
| Random-predictor variance decomposition and Chebyshev test sizes | Risk estimation after conditional variance and concentration | The earlier adaptation of D2L 1.0.3 §2.6.8, Exercise 3, parts 1–2, and its extensions remain archived. Chapter 1 instead examines which assumptions make its existing expectation and convergence arguments work. |
| Mean, variance, and convergence with shared labels | Probability or evaluation after variance and convergence have been developed | The within/between-observation independence examples remain in §1.1, without requiring error averages before evaluation is introduced. |

**Cornell handout.** The supplied [HW1 PDF](</Users/ec/assets/books/math/cambridge/text/AI/CS 4780/hw1_2018.pdf>)
is headed “CS4780/5780 Homework 1,” due September 13, 2018. Its Problem 1 is
about **image categories**, not speakers or patients; citations here were
checked against that specific file. The PDF links to the local handout, so
that link requires the file to remain at its current location. The
[Fall 2018 course page](https://www.cs.cornell.edu/courses/cs4780/2018fa/)
provides course context, not a verified public download of this assignment.
Problems 2–3 belong with nearest neighbors and dimensionality, not Chapter 1.

**Other source details.** Caltech's links lead to the self-paced course's
published assignments; the notes point to those questions rather than
reproducing them. MIT's notes are by the 6.390 staff (formerly 6.036), under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/);
the adaptations are identified beside the exercises. UML is Shai
Shalev-Shwartz and Shai Ben-David's *Understanding Machine Learning: From
Theory to Algorithms* (2014), available from the [authors' site](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/).
D2L is Aston Zhang, Zachary C. Lipton, Mu Li, and Alexander J. Smola's
*Dive into Deep Learning*; the archived exercise identifiers refer to
[the 1.0.3 edition](https://d2l.ai/chapter_preliminaries/probability.html#exercises). A freely readable source is not necessarily openly licensed.

### Sources for the wider notes

The following is a coverage map for later selection, not a claim that their
individual exercises have already been curated or completed. Chapter and
section coverage has been checked; exact future problem numbers must still
be verified before adding them beside the relevant exposition.

| Material in these notes | Broader source pool |
| --- | --- |
| Probability, estimation, and Naive Bayes (Chapters 2 and 9) | D2L §§2.6, 22.7, 22.9; UML Chapter 24, including §24.2 on Naive Bayes |
| Risk, learning objectives, and generalization (Chapters 1 and 3) | UML Chapters 2–5 and 11; Caltech HW1–2 |
| Regression and classification (Chapters 4–5) | UML Chapter 9; MIT 6.390 Chapters 2, 4, and 5 |
| Nearest neighbors (Chapter 6) | The supplied Cornell HW1, Problem 2; UML Chapter 19 |
| Clustering (Chapter 7) | UML Chapter 22, especially §22.2 on k-means |
| PCA (Chapter 8) | UML Chapter 23, especially §23.1 |
| Later neural networks, representation learning, transformers, and reinforcement learning | [MIT 6.390 Chapters 6–12](https://introml.mit.edu/notes/); [D2L](https://d2l.ai/) |

## Additional Cornell handouts

The three supplied handouts below have been inspected against the current
chapter contents. They chiefly supply practice for later concepts and
remain candidates for those concepts. The selections here are candidates for
those later chapters, not additional exercises inserted into the PDF or
records of completed work. Start with the recommended problems when their
concepts are reached; the remaining items are optional or deferred.

| Supplied source | Header and extent |
| --- | --- |
| [HW2](</Users/ec/assets/books/math/cambridge/text/AI/CS 4780/hw2_2018.pdf>) | “CS 4780/5780 Homework 2,” due September 25, 2018; four perceptron problems, two pages |
| [HW3](</Users/ec/assets/books/math/cambridge/text/AI/CS 4780/hw3_2018.pdf>) | “CS4780/5780 Homework 3,” due October 2, 2018; one problem, “Estimating Probabilities from data,” with three numbered parts, one page |
| [HW4](</Users/ec/assets/books/math/cambridge/text/AI/CS 4780/hw4.pdf>) | “CS 4780/5780 Homework 4,” due October 18, 2018; five problems, three pages |

These are references to the supplied local files; their links require those
files to remain in place. The assignment deadlines identify the source
versions, not personal study deadlines.

### Recommended selections

| Concept and placement | Exact source | Why select it |
| --- | --- | --- |
| Gaussian MLE, after §2.8 | HW3, “Estimating Probabilities from data,” part 1, p. 1 | Extends the existing Bernoulli likelihood calculation to a vector parameter; requires both a stationary point and a Hessian check. |
| Gaussian MAP, after §2.12 | HW3, part 2, p. 1 | Makes the effect of a Gaussian prior explicit in a different model from the existing Beta–Bernoulli example. |
| Full Gaussian posterior, after the Gaussian MAP problem | HW3, part 3, p. 1 | Requires the posterior covariance as well as its location; distinguishes recovering a distribution from finding its mode. Keep parts 1–3 as one linked sequence even though they connect to several subsections. |
| Executing the perceptron, after §5.6 | HW2, Problem 1, p. 1 | A small hand-worked update sequence makes the stopping condition and order of examples concrete. |
| Perceptron updates as a sum, after §5.7 | HW2, Problem 4, p. 2 | Reconstructs weights from update counts; tests understanding of the algorithm rather than repeating the convergence proof. |
| Margin normalization and the limits of a convergence bound, after §5.8 | HW2, Problem 3(a)–(c), pp. 1–2 | Applies the proof to a concrete dataset and then changes that dataset. State the theorem's assumptions before attempting each bound. |
| Bayes classification with conditionally independent binary features, in Chapter 9 after the factorized classifier | HW4, Problem 1(a)–(b), p. 1 | The one-coin to four-coin progression connects Bayes' rule, class priors, and the Naive Bayes product. Part (a) is also optional Bayes-rule practice after §2.3. |

### Optional or deferred selections

| Concept | Exact source | Selection decision |
| --- | --- | --- |
| Training versus test error for a converged perceptron | HW2, Problem 2(a)–(b), p. 1 | Optional after §§1.5 and 5.6. The current Chapter 1 exercises already examine evaluation independence more deeply; this is an algorithm-specific application. Resolve the label convention below before attempting it. |
| Gaussian Naive Bayes and linear decision boundaries | HW4, Problem 2(a)–(c), pp. 1–2 | A strong later extension of Chapter 9. Defer until Gaussian class-conditional feature models and log odds have been introduced; the current factorized classifier alone does not develop all that setup. |
| Logistic likelihood and its gradient | HW4, Problem 3, parts 1 and 2(a)–(b), p. 2 | Reserve for a logistic-regression section. A thresholded linear score and the perceptron do not yet supply the probabilistic model this problem uses. |
| Step-size effects in gradient descent | HW4, Problem 4, parts 1–2, p. 2 | Reserve for optimization. Compare the specified trajectories without assuming that either step size guarantees convergence. |
| Matrix least squares on a symmetric one-dimensional dataset | HW4, Problem 5, parts 1–2, pp. 2–3 | Optional practice after §4.7. Useful as a compact independent calculation, but it does not replace the richer derivations and worked matrix example already in Chapter 4. |

### Clarifications before attempting the handouts

These clarify notation or missing assumptions without giving the solutions.

- **HW2, Problems 1 and 4:** use the Chapter 5 convention of zero initial
  weights, unit-step updates, and no separate bias unless explicitly added.
  Update when the signed score is nonpositive. In Problem 4 the initialization
  is not stated; reconstruction requires it to be specified.
- **HW2, Problem 2:** the supplied PDF literally gives labels as
  `{-10, +10}` while defining predictions as `sign(w · x)`. Either recode the
  labels to `{-1, +1}` or multiply predictions by 10 before comparing labels
  for zero-one error. Do not compare the two encodings directly.
- **HW2, Problem 3:** §5.8 normalizes both the separating normal and the
  input scale before using its margin bound. Distinguish the distance in
  the original coordinates from the normalized margin. Adding a bias would
  change the stated classification problem, so keep the origin-passing
  formulation when checking the theorem's assumptions.
- **HW4, Problem 1:** take the two hats to be equally likely and the four
  coin flips to be independent conditional on the selected hat. The first
  part does not explicitly give the hat-selection probability; without a
  choice of prior its numerical posterior is not uniquely determined.
- **HW4, Problem 2:** use a positive variance for each feature shared by the
  two classes. Make clear whether the source's symbol `σ` denotes variance
  or standard deviation; the exercise's essential assumption is sharing
  that parameter across classes for each feature.
- **HW4, Problem 5:** the handout stacks feature vectors as **columns**;
  Chapter 4 stacks observations as **rows**. Transpose the design-matrix
  convention consistently before using the normal equations, and retain
  the handout's unnormalized sum of squared residuals when reporting loss.

## Linear models and least squares

**Recorded exposition and optional practice**

The intercept and slope derivation associated with Princeton's
Problem 1.1.3 belongs to the
[main linear-models chapter](../chapters/04-linear-regression.tex), not a
separate exercise solution. That chapter also records equal-input
degeneracy, the projection interpretation, and a worked numerical check.
The multiple-regression model, loss, normal equations, and full-column-rank
solution are also recorded. These are descriptions of written notes, not
claims of independent exercise completion. Optional practice:
- [ ] Reconstruct the recorded uniqueness argument: what if every input value
  is identical? Why is the fitted prediction still unique at that input?
- [ ] Derive what happens to the optimal line if every target value is
  increased by the same constant.
- [ ] Optional computational check: implement least squares with a tiny
  dataset and compare analytic, NumPy, and gradient-descent solutions.

For additional written/coding practice consult the
[Berkeley CS189 Spring 2025 homework archive](https://people.eecs.berkeley.edu/~jrs/189s25/)
or [Stanford CS229 public problem sets](https://see.stanford.edu/Course/CS229).
Select individual questions rather than treating either full course as a
second curriculum.

## Probability, inference, and estimation

The existing reference chapter is
[`../chapters/02-probability-and-inference.tex`](../chapters/02-probability-and-inference.tex).

Candidate sources: [Princeton COS324 Spring 2019 assignments](https://www.cs.princeton.edu/courses/archive/spring19/cos324/)
(several have posted solutions),
[Stanford CS229 archive](https://see.stanford.edu/Course/CS229), and
[Mathematics for Machine Learning](https://mml-book.com/).
Specific questions will be selected after deciding which idea needs practice.

## Optimization and generalization

Sources to sample:
[Berkeley CS189 homework and past exams](https://people.eecs.berkeley.edu/~jrs/189s25/),
[Stanford CS229 assignments with solutions](https://see.stanford.edu/Course/CS229),
and [Mathematics for Machine Learning](https://mml-book.com/).
Favor derivations, counterexamples, and sensitivity to assumptions.

## Classification and statistical learning

Sources to sample:
[Berkeley CS189 homework and exams](https://people.eecs.berkeley.edu/~jrs/189s25/),
[Stanford CS229 assignments](https://see.stanford.edu/Course/CS229), and
[An Introduction to Statistical Learning (Python edition)](https://www.statlearning.com/),
which has chapter labs and practice material.

## Unsupervised learning and dimensionality reduction

Sources to sample:
[Princeton COS324 Spring 2019 assignments](https://www.cs.princeton.edu/courses/archive/spring19/cos324/),
[Berkeley CS189](https://people.eecs.berkeley.edu/~jrs/189s25/), and
[Mathematics for Machine Learning](https://mml-book.com/).
Test geometric interpretations alongside algebraic derivations.

## Neural networks and modern deep learning

Use Bishop's derivations and selectively supplement them with
[Berkeley CS189](https://people.eecs.berkeley.edu/~jrs/189s25/)
and hands-on experiments.
Potential tasks include verifying a gradient analytically and numerically,
then implementing a minimal version from scratch.

## Reinforcement learning

Use the relevant Princeton COS324 notes as a supplementary reference when
extending beyond the current Cornell study sequence.
Choose a small MDP that can be solved by hand before implementing value
iteration or a related algorithm. Add exact exercise references when vetted.

## General-purpose sources

These are **exercise pools**, not additional courses to complete:

- [Princeton COS324 Spring 2019: six archived assignments and some solutions](https://www.cs.princeton.edu/courses/archive/spring19/cos324/)
- [Berkeley CS189 Spring 2025: seven homework assignments, past exams and solutions](https://people.eecs.berkeley.edu/~jrs/189s25/)
- [Stanford CS229 Engineering Everywhere: four problem sets and solutions](https://see.stanford.edu/Course/CS229)
- [Mathematics for Machine Learning: end-of-chapter exercises](https://mml-book.com/)
- [An Introduction to Statistical Learning with Applications in Python: labs and exercises](https://www.statlearning.com/)

Do not infer that archived Princeton or Stanford syllabi match the Cornell
study sequence. Match practice to the *concept*, then verify
the specific assignment, problem number, and availability before using it.
