# AI/ML exercises by concept

The permanent notes are the **single concept-organized PDF** from
[`../main.tex`](../main.tex). This file is only a lightweight index of
practice resources and candidate exercises, not a second set of course notes
or a record of completed work.

## Selection rule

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
