# AI and machine learning capture queue

Use this file for questions and rough ideas before they become
part of the permanent LaTeX reference.

## Linear models: questions for independent reconstruction

Source: [Princeton Chapter 1, Linear Regression](https://princeton-introml.github.io/files/ch1.pdf),
a supplementary source alongside the current Cornell course guide;
see [course resources](README.md).

The permanent notes now contain the intercept and slope derivation, the
equal-input case, normal-equation geometry, and numerical verification.
The multiple-regression model, loss, normal equations, and full-column-rank
solution are recorded. Written exposition does not establish independent
recall, and the questions below remain open practice.

- [ ] What do the model class, its parameters, and its predictions each represent?
- [ ] Reconstruct the intercept and slope argument associated with Problem
  1.1.3, including what happens when all inputs coincide. See
  `chapters/04-linear-regression.tex`.
- [ ] Reconstruct the multiple-regression solution from the recorded model and loss.
- [ ] Why is a small training loss not sufficient evidence of accurate predictions on new data?
- [ ] What insight deserves a lasting place in a concept-based section on linear models?

## Questions to revisit

- [ ] Bishop, Chapter 2, Figure 2.1: Why is the variation from hidden
  \(X_2\) aleatoric if a one-input model seems incomplete?
  Revisit the distinction between information unavailable at prediction
  time and a model that unnecessarily omits an available feature,
  using the conditional and marginal probability material now recorded in
  `chapters/02-probability-and-inference.tex`. Uncertainty discussion:
  `chapters/03-decision-theory.tex`. This question has not been marked resolved.
