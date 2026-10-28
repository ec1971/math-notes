# AI and machine learning notes: content map and organization audit

Pre-reorganization audit for Jingchao Liu · 28 October 2026

**Status:** the organizational proposal has now been applied to the chapter
sources. This document preserves the earlier inventory and duplication review;
the current chapter map is in [README.md](README.md), and the rebuilt PDF
contains the revised section hierarchy. The rewrite also preserves the newer
Chapter 9 discussion of sparse exact matches, binary feature combinations,
and continuous inputs, which was added after this audit snapshot.

Snapshot: `06468f8829099436146838e3c033119815324ee7`. The working tree was
clean when this review began. The compiled document's source of truth is
[main.tex](main.tex), which includes **nine chapters and 42 numbered
subsections**. Section numbers below follow that inclusion order. Source
links with line anchors point to the pinned snapshot, so later moves do not
change the passages they identify.

This is an inventory and an editorial assessment of the written material.
“Developed” means that the explanation or argument is present, not that it
has been independently reconstructed or mastered. The audit does not verify
the external sources or certify every mathematical claim. No chapter source
has been edited as part of this draft.

Navigation: [Overview](#1-what-the-document-currently-contains) ·
[Detailed outline](#2-detailed-outline-of-the-current-document) ·
[Duplicates and overlaps](#3-duplication-and-overlap-register) ·
[Distinctions to preserve](#4-related-ideas-that-should-remain-distinct) ·
[Unfinished work](#5-coverage-limits-unfinished-work-and-stale-descriptions) ·
[Proposed navigation](#6-a-clearer-navigation-outline-using-only-existing-material) ·
[Editing order](#7-suggested-editing-order)

## 1. What the document currently contains

The document has three broad strands:

1. **Learning, probability, and decisions:** Chapters 1–3 introduce the
   learning problem, its probability language, estimation, and optimal rules.
2. **Supervised methods and their geometry:** Chapters 4–6 cover least squares,
   linear classification/perceptron, and nearest neighbors.
3. **Unsupervised methods and generative classification:** Chapters 7–9 cover
   clustering, the foundations being assembled for PCA, and the opening
   empirical-counting discussion for Naive Bayes.

| Current chapter | What is actually developed | Main organizational finding |
| --- | --- | --- |
| 1. Supervised Learning | Features, hypotheses, generalization, model selection, and held-out evaluation | The evaluation subsection is much richer than its title suggests; risk definitions overlap Chapter 3. |
| 2. Probability and Inference | Probability foundations **and** a substantial coin-based MLE/Bayesian inference treatment | Most estimation material is hidden inside one numbered subsection, 2.7. |
| 3. Decision Theory | Population-optimal prediction, Bayes classification, generative/discriminative modeling, ERM, and uncertainty | Several related but distinct roles share one chapter; its opening probability setup repeats earlier foundations. |
| 4. Linear Regression | Scalar and matrix least squares, derivations, projection geometry, and worked calculations | The scalar presentation is finely divided, whereas the entire matrix treatment is one subsection. |
| 5. Linear Classification and the Perceptron | Hyperplane geometry, thresholding, updates, and a finite-update convergence proof | The last subsection contains most of the perceptron chapter, including material invisible in the numbered contents. |
| 6. k-Nearest Neighbors | The rule, metrics, binary 1-NN asymptotics, dimensionality, intrinsic structure, and cost | A comparatively coherent sequence from method to guarantee to limitations. |
| 7. Clustering and Unsupervised Learning | k-means objectives and Lloyd-step monotonicity | The pairwise/centroid identity and its summation tutorial dominate the first subsection. |
| 8. Principal Component Analysis | Eigenvectors, orthogonal changes of basis, empirical covariance, and Gaussian motivation | Preparatory material is present; the actual PCA optimization and projection procedure are not yet written. |
| 9. Naive Bayes | Empirical joint, marginal, and conditional probabilities by counting | The chapter stops before the defining conditional-independence model and Naive Bayes classifier. |

The main difficulty is **uneven depth in the hierarchy**, together with
some repeated foundational explanations. A long explanation is not itself
a duplicate: many expansions preserve useful questions about what is fixed,
what is random, or why an algebraic step works.

## 2. Detailed outline of the current document

### Chapter 1 — Supervised Learning

[Source](chapters/01-supervised-learning.tex)

**Role:** establish what is learned, from which data, and how the learned
rule should be evaluated.

#### 1.1 The Supervised Learning Setup

[Source, line 5](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/01-supervised-learning.tex#L5)

- Defines the indexed examples, input space, output space, and the full
  observation as an input–label pair; records covariate/response terminology.
- Introduces the unknown joint distribution and the i.i.d. assumption.
  Distinguishes random pairs before observation from recorded values.
- Uses email spam detection to distinguish available training labels from
  unknown labels at prediction time.
- Explains feature maps from raw objects into numerical vectors. Examples
  include patient records, word counts, binary word presence, and RGB pixels.
- Defines sparse versus dense representations, including the count of nonzero
  coordinates and why the “zero norm” is not a norm.
- Preserves representation caveats: category codes are not inherently
  quantities; bag-of-words loses word order; high dimension is not the same
  as density; different raw inputs can collapse to one feature vector.
- Distinguishes binary classification, multiclass classification, and
  regression. The historical word “regression” does not imply a linear rule;
  a numerical score can also be converted into a class label.

**Internal progression:** observed pairs → sampling model → numerical
representation → task type. The feature material is substantial enough to
be a distinct subsection if the hierarchy is revised.

#### 1.2 Training, Prediction, and Generalization

[Source, line 171](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/01-supervised-learning.tex#L171)

- Separates the algorithm that maps a training sample to a hypothesis from
  the hypothesis that maps a new input to a prediction.
- Defines generalization through performance on an independent fresh draw.
- Explains what the same-distribution assumption contributes and why
  distribution shift weakens the link between training and future performance.

**Status:** a focused conceptual introduction; the formal risk and evaluation
arguments occur later.

#### 1.3 Hypothesis Classes

[Source, line 222](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/01-supervised-learning.tex#L222)

- Defines a hypothesis class as candidate functions, distinct from the
  algorithm selecting a function and from the domain/codomain alone.
- Compares affine and quadratic rules with the same input and output spaces.
  A function outside the affine family cannot be represented exactly merely
  by supplying more observations.
- Gives a patient-readmission decision-tree example.
- Mentions No Free Lunch as a qualified motivation for comparing model
  families, without stating or proving a formal version.

**Useful distinction to retain:** a representation choice, a hypothesis-class
choice, and fitting the parameters of one hypothesis are different decisions.

#### 1.4 Training, Validation, and Test Splits

[Source, line 308](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/01-supervised-learning.tex#L308)

- Introduces sample-average loss and population expected loss, with forward
  references to Chapter 3.
- Defines the roles of training, validation, and testing; explains leakage,
  context-dependent split sizes, and the tradeoff between fitting data and
  evaluation precision.
- Works through a hypothetical 10,000-email example: a 7,000/1,500/1,500 split,
  three candidate model families, selection by validation error, then testing
  the chosen model. The numerical errors are explicitly illustrative.
- Explains that validation influences model choice even when it does not fit
  the weights, so its winning score can exploit sampling fluctuations.
- Reintroduces test loss and population risk, distinguishing observed averages
  from expectations.
- Derives unbiasedness of the test average for a fixed hypothesis and explains
  convergence in probability under the stated i.i.d./integrability assumptions.
- Discusses duplicate emails, temporal splits, distribution shift, and matching
  the evaluation design to the actual deployment task.

**Structural issue:** this subsection contains both the practical split
protocol and the mathematical justification of test-risk estimation. Those
are good candidates for separate subsections, rather than repeating the risk
setup before each discussion.

### Chapter 2 — Probability and Inference

[Source](chapters/02-probability-and-inference.tex)

**Role:** supply the probability language and, in its latter half, develop
parameter estimation and Bayesian inference through one sustained coin example.

#### 2.1 Random Variables and Probability Notation

[Source, line 8](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/02-probability-and-inference.tex#L8)

- Probability space, random variable as a measurable function, realized value,
  event, and probability of the event.
- Distribution versus PMF versus one numerical PMF evaluation; a biased coin
  illustrates all three.
- Joint and conditional PMFs, normalization at a fixed conditioning value,
  and positivity requirements on conditioning events.
- A careful translation of Bishop's compact notation. In particular, a
  distribution denoted informally by `p(X)` differs from the literal random
  variable obtained by evaluating a PMF at a random input.
- Densities, interval probabilities, and replacing sums by integrals.

**Status:** this is the natural home for the document's probability notation.

#### 2.2 Conditional Expectation and Total Expectation

[Source, line 104](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/02-probability-and-inference.tex#L104)

- Expands an expectation under the joint PMF.
- Uses factorization into a conditional PMF and a marginal PMF to derive the
  inner conditional average and the outer input average.
- States the general integrable-variable identity beyond the discrete derivation.

**Dependency issue:** the derivation uses the product rule before the dedicated
sum/product-rule subsections. The identities are already introduced in 2.1,
so this is a presentation dependency rather than an absent definition.

#### 2.3 Covariance

[Source, line 143](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/02-probability-and-inference.tex#L143)

- Defines population covariance, variance, and the covariance matrix.
- Explains the centered outer product and its entries.
- Records covariance of linear combinations and directional variance
  `Var(aᵀX) = aᵀΣa`.

**Connection:** this is the population foundation for the later empirical
covariance discussion in PCA; those two discussions should be linked, not
treated as identical material.

#### 2.4 Sum Rule (Marginalization)

[Source, line 176](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/02-probability-and-inference.tex#L176)

- Derives empirical marginal frequencies from a table of joint counts.
- Separates an exact counting identity from estimating unknown population
  probabilities.
- States and proves the discrete sum rule through a disjoint union of events;
  independence is not needed.
- Gives a ten-trial count-table example.
- Connects marginalization to an unobserved input in the sine example and to
  integration for continuous variables.

#### 2.5 Product Rule and Bayes' Theorem

[Source, line 256](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/02-probability-and-inference.tex#L256)

- Derives the product rule from conditional probability and obtains Bayes' rule.
- Deals explicitly with zero-prior cases and the positive-probability
  conditions required by ratio definitions.
- Interprets the denominator as the sum of unnormalized likelihood-times-prior
  weights; explains why normalization preserves relative weights.
- Works a two-machine numerical example, with posterior probabilities 12/19
  and 7/19.
- Translates Bishop's symbolic sum/product/Bayes expressions into pointwise
  statements over possible values.

**Overlap:** the same normalization mechanism is explained again for unknown
coin parameters in 2.7 and used for generative classification in 3.5.

#### 2.6 Conditional Independence of Events

[Source, line 351](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/02-probability-and-inference.tex#L351)

- Motivates conditioning through wet sidewalks and rain, with an explicit
  caveat about remaining causes.
- Defines conditional independence of events by a conditional factorization.
- Derives its equivalence to “learning B adds no information about A once C
  is known,” under the additional positivity condition needed for the ratio.
- Explains why the factorization can still be meaningful when the ratio is not.

**Coverage limit:** this currently treats events. The feature-wise conditional
independence assumption needed for Naive Bayes has not yet been developed.

#### 2.7 Estimating Probabilities from Data

[Source, line 415](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/02-probability-and-inference.tex#L415)

This one numbered subsection is effectively a small chapter. Its internal
outline is:

1. **Empirical probabilities.** A ten-toss sample has four heads and six tails.
   Frequencies are indicator averages. The empirical distribution is defined
   for events, including repeated observations and exact probability identities
   under the empirical law.
2. **Maximum likelihood.** Choose an i.i.d. Bernoulli sampling model, then vary
   the parameter with the observed data fixed.
3. **Count versus ordered-sequence likelihood.** The binomial coefficient
   changes the probability of the observed event but not the maximizing bias.
4. **Log-likelihood.** Monotonicity of logarithms, removal of parameter-independent
   factors, and the distinction between interior and boundary cases.
5. **The MLE calculation.** Derives the empirical proportion; uses the second
   derivative and mean-value arguments to establish a unique global maximum;
   handles all-heads and all-tails data separately.
6. **Smoothing.** Adds symmetric imaginary counts, rewrites the result as a
   weighted average with 1/2, and explains the sample-size/prior-strength tradeoff.
7. **Frequentist and Bayesian parameter views.** Fixed unknown parameter versus
   a probability distribution representing uncertainty; likelihood, prior,
   posterior, and the role of the evidence.
8. **A Bayesian-quantity table.** Collects the meanings of the prior, likelihood,
   and posterior.
9. **Two possible coins.** A discrete prior over biases 0.5 and 0.8, two observed
   heads, the common evidence 0.445, and posterior probabilities about 0.281/0.719.
10. **A Beta prior.** Defines its density and derives the posterior kernel by
    multiplying likelihood and prior and combining exponents.
11. **MAP estimation.** Reuses the MLE maximization with adjusted counts, records
    conditions for an interior mode, and identifies symmetric smoothing as MAP
    for a particular Beta prior.
12. **Interpreting MAP.** Log-likelihood plus log-prior, asymmetric pseudocounts,
    limits of the imaginary-count interpretation, and an `O(1/n)` comparison
    with MLE for a fixed prior and interior mode.
13. **Posterior prediction.** Integrates predictions over the posterior rather
    than selecting one parameter. Gives the Beta-Bernoulli predictive formula,
    the five-heads example yielding 6/7 under a uniform prior, and the analogous
    supervised-learning integral.

**Status:** substantial inference content is present, not merely an opening
MLE discussion. The posterior's Beta form and mean are used, but a derivation
of the Beta normalizer and moment formula is not included. Several sentences
still say Bayesian inference or specific priors will be studied separately,
even though their treatment now follows immediately.

### Chapter 3 — Decision Theory

[Source](chapters/03-decision-theory.tex)

**Role:** distinguish the best rule under a known distribution from learning
a rule from an unknown distribution.

#### 3.1 Probability Setup

[Source, line 11](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/03-decision-theory.tex#L11)

- Introduces input/output random variables, realized pairs, a two-feature
  color-label example, and the fixed joint law.
- Specifies the known-distribution benchmark and measurability convention.
- Defines joint and input marginal distributions on measurable sets.

**Overlap:** Chapters 1 and 2 already introduce these objects. The explicit
known-law benchmark and general measure formulation add something; most
notation could be recalled much more briefly.

#### 3.2 Loss Functions and Population Risk

[Source, line 52](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/03-decision-theory.tex#L52)

- Defines loss with prediction-first/truth-second argument order.
- Distinguishes random loss on a fresh observation from deterministic population
  risk for a fixed rule and fixed distribution.
- Gives expected-risk and probability-integral formulations.
- Treats zero-one, squared, and absolute losses, including robustness and
  differentiability differences.
- States the mean/median distinction for constant optimal predictions.
- **Explicit TODO:** derive the median minimization property of absolute loss.

#### 3.3 Optimal Prediction under Squared Loss

[Source, line 132](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/03-decision-theory.tex#L132)

- Writes EPE under the joint distribution, then reorganizes it by conditioning
  on the input.
- Develops a substantial finite example with two possible input vectors and
  four input–output outcomes. A fixed rule gives EPE 1.96, checked both by
  conditional averaging and by the joint distribution.
- Switches explicitly from evaluating a fixed rule to optimizing candidate
  predictions at the same fixed inputs. Explains which quantities are random,
  which are fixed, and why unrestricted predictions can be chosen independently.
- Proves the decomposition into conditional variance plus squared displacement
  from the conditional mean; the mixed term vanishes by centering.
- Derives pointwise minimization and overall optimality by averaging, with
  moment/measurability qualifications and the restriction to unrestricted rules.
- Interprets avoidable versus unavoidable squared error.
- Revisits the finite example: optimal predictions 3.8 and 1.5, conditional
  variances 2.56 and 0.75, and optimal overall EPE 1.836.

**Keep:** the numerical example, the proof, and the check play different roles.
The particularly valuable personal explanation concerns fixing an input versus
fixing the prediction rule; it should not be lost in a shorter rewrite.

#### 3.4 Bayes Optimal Classification

[Source, line 442](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/03-decision-theory.tex#L442)

- Defines the posterior-probability maximizing classifier for finite labels.
- Uses spam probabilities 0.8/0.2 to distinguish a maximum probability from
  its maximizing label and to explain tie-breaking.
- Proves optimality for zero-one loss using conditional error `1 − P(Y=c|x)`.
- Explains residual classification error and the rule's role as a benchmark
  requiring unknown true probabilities.

#### 3.5 Generative and Discriminative Classification

[Source, line 492](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/03-decision-theory.tex#L492)

- Bridges known-distribution optimality to estimating distributions from data.
- Contrasts directly modeling the label posterior with modeling class priors
  and class-conditional features.
- Uses Bayes' rule to obtain the generative classifier and drops the common
  evidence when comparing labels; distinguishes masses from densities.
- Names logistic regression and Naive Bayes as examples; notes that the
  perceptron need not estimate either distribution.

**Boundary:** this is a modeling-taxonomy discussion, not a derivation of
logistic regression or of the Naive Bayes independence assumption.

#### 3.6 Empirical Risk and Generalization

[Source, line 539](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/03-decision-theory.tex#L539)

- Defines empirical risk and gives its classification/squared/absolute forms.
- Distinguishes randomness of an empirical average from randomness of the
  population risk of a rule learned from random data.
- Defines ERM over a hypothesis class and explains minimum versus minimizer,
  including examples with one and two minimizing inputs.
- Notes that minimizers need not exist or be unique.
- Constructs a memorizing rule with zero training loss and uninformative
  predictions at unseen inputs; connects this to overfitting and evaluation.

**Overlap:** this is the formal treatment already previewed in 1.4. The
memorization construction contributes more than repeating the warning that
training performance need not generalize.

#### 3.7 Uncertainty in Prediction

[Source, line 648](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/03-decision-theory.tex#L648)

- Defines epistemic and aleatoric uncertainty.
- Uses rare-condition lesion classification and a known fair coin to separate
  lack of knowledge about a distribution from randomness under a known law.
- Explains how adding prediction-time information differs from collecting more
  samples with the same limited features.
- Gives image-versus-biopsy and hidden-input sine examples. In the latter,
  varying an unobserved input differs from fixing that input across observations.
- Qualifies “irreducible” relative to available information and distinguishes
  an unavailable input from deliberately omitting an available one.
- **Explicit TODO:** revisit hidden variables, misspecification, and irreducible
  uncertainty. The same open question remains in `scratch.md`.

### Chapter 4 — Linear Regression

[Source](chapters/04-linear-regression.tex)

**Role:** turn a squared-error empirical objective into an explicitly fitted
affine rule, first in scalar coordinates and then in matrix form.

#### 4.1 Simple Linear Regression

[Source, line 5](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/04-linear-regression.tex#L5)

- Defines slope, intercept, residual, and the sample MSE for height/weight data.
- Defines sample means, with a numerical example, and distinguishes them from
  population expectations. The fitting calculation requires no sampling model.

#### 4.2 Deriving the Least-Squares Line

[Source, line 50](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/04-linear-regression.tex#L50)

- A boxed derivation differentiates both parameters, interprets the two residual
  balancing conditions, obtains the scalar normal equations, eliminates the
  intercept, and solves for the coefficients.
- Rewrites the slope using centered sums and explains covariance/variance intuition.
- Expands the loss around a stationary point to establish global minimality.
- Distinguishes uniqueness when inputs vary from the family of solutions when
  every input has the same value.

#### 4.3 Geometric Meaning of the Normal Equations

[Source, line 170](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/04-linear-regression.tex#L170)

- Places prediction and residual vectors in observation space, with prediction
  subspace spanned by the constant and input columns.
- Reinterprets the residual conditions as orthogonality to that subspace.
- Uses the projection theorem and Pythagoras to explain existence and unique
  fitted predictions, even when parameters are not unique.
- Previews the matrix normal equations used again in 4.6.

**Keep:** algebraic and geometric arguments establish different mechanisms;
they are complementary explanations of the same optimum.

#### 4.4 The Optimal Intercept for a Fixed Slope

[Source, line 252](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/04-linear-regression.tex#L252)

- Optimizes only the intercept while leaving the slope arbitrary.
- Uses the second derivative to establish the unique intercept minimum.
- Distinguishes a line of parameter choices from their family of prediction
  lines in data space. All prediction lines pass through the sample-mean point.
- Includes a schematic and explains reduction from two parameters to one.

**Overlap:** the intercept formula already appears during 4.2. This subsection's
added content is the partial-minimization and rotating-line interpretation,
not a second formula that needs to be discovered independently.

#### 4.5 Numerical Verification

[Source, line 333](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/04-linear-regression.tex#L333)

- Works the three height/weight observations through sums and normal equations.
- Obtains slope 35/13 and intercept −510/13.
- Checks residual sums, height-weighted residual sums, and MSE 50/3.

**Status:** a worked numerical calculation, not a documented coding experiment.

#### 4.6 Multiple Linear Regression: Model and Least Squares

[Source, line 397](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/04-linear-regression.tex#L397)

This subsection contains several distinct layers:

1. **Model and notation:** individual scalar features, input vectors, observed
   versus predicted outputs, candidate versus fitted coefficients, and augmentation
   by a leading constant coordinate.
2. **Design matrix:** observations as rows, features as columns, and one scalar
   prediction versus the vector of all training predictions.
3. **Objective:** scalar residuals, residual vector, RSS, and why dividing by the
   number of observations preserves the minimizer.
4. **Fitting:** derives the gradient componentwise and packages the scalar
   first-order conditions into the matrix normal equations.
5. **Existence and uniqueness:** full-column-rank inverse formula; dependent
   columns can give nonunique coefficients but a unique projected prediction.
6. **Prediction:** uses the fitted coefficients on a new augmented input.
7. **Geometry of the fitted rule:** affine hyperplane in input–output space,
   constant additive feature effects, input gradient, and the distinction from
   the coefficient gradient used during fitting.
8. **A full shape-tracking example:** four observations and two features;
   builds a 4×3 matrix, uses candidate coefficients `(1,2,1)`, computes
   predictions `(5,5,2,4)`, residuals `(1,0,2,−1)`, RSS 6, and MSE 1.5.
9. **Candidate improvement and new prediction:** changes the intercept to lower
   RSS to 5 without claiming optimality; predicts 8 at a new input using the
   original candidate. A residual diagram separates observation indices from
   actual input coordinates.

**Structural issue:** a broad mathematical treatment and a long notation tutorial
are buried under the same subsection. The shape example is useful, but should
be visibly distinguishable from the general derivation and fitted-rule geometry.

### Chapter 5 — Linear Classification and the Perceptron

[Source](chapters/05-linear-classification.tex)

**Role:** develop affine-boundary geometry, then use it for a concrete learning
algorithm and its convergence analysis.

#### 5.1 Hyperplanes

[Source, line 10](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/05-linear-classification.tex#L10)

- Defines hyperplanes, derives the affine equation from a point and normal,
  and explains offset and rescaling.
- Distinguishes tangent displacements from position vectors on a shifted plane;
  writes the plane as a translate of the normal's perpendicular subspace.
- Works the line `2x₁ + 3x₂ = 5`, with normal `(2,3)`, a base point, and a
  checked perpendicular displacement; includes a diagram.
- Introduces perpendicular-distance intuition and the invariance under added
  coordinates parallel to the boundary.

#### 5.2 Linear Regression Used for Classification

[Source, line 126](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/05-linear-classification.tex#L126)

- Encodes two classes by 0 and 1, fits an unrestricted real-valued score, and
  thresholds at 0.5; the score is not constrained to be a probability.
- Distinguishes a regression graph in input–output space from a decision
  boundary in input space through a horizontal slice and projection.
- Gives the score `0.1 + 0.1x₁ + 0.1x₂`, boundary `x₁+x₂=4`, sample scores
  0.3/0.7, and a fixed-coordinate slice crossing at score 0.5.
- Includes shaded prediction regions and a dimension/purpose comparison table.

**Keep:** this is a classification application of the regression geometry,
not simply another copy of a fitted regression surface.

#### 5.3 Distances to Hyperplanes

[Source, line 256](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/05-linear-classification.tex#L256)

- Derives the perpendicular-distance formula by Cauchy–Schwarz and constructs
  the point where equality is attained.
- Explains why parallel movements preserve distance and illustrates this.
- Appends opposite extra coordinates to two points: pairwise distance grows
  to `sqrt(1+4M²)` while both boundary distances stay 1.
- Explains relative versus absolute margin and the geometric possibility of
  prediction-changing perturbations. Does not claim that high dimension alone
  forces small absolute margins or that k-NN boundaries are hyperplanes.

#### 5.4 Linear Separability and the Perceptron

[Source, line 360](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/05-linear-classification.tex#L360)

This subsection contains the following sequence:

1. **Motivation and limitation:** a separating line example, crosses inside a
   ring as a counterexample to linear separability, and a qualified comparison
   with nearest neighbors in high-dimensional representations.
2. **Formal separability and prediction:** strict signed-score condition,
   affine sign rule, and a boundary tie convention.
3. **Bias augmentation:** absorbs the intercept into one inner product; explains
   why the new origin-passing hyperplane restricts to the original affine boundary.
4. **Worked geometry:** recovers `x+y=2` as the intersection of `x+y−2z=0`
   with `z=1`, with the paired 2D/3D illustration.
5. **Prediction cost:** `O(d)` linear prediction versus a direct `O(nd)` neighbor search.
6. **Orientation and angles:** the same geometric boundary can exchange predicted
   labels when its normal reverses; connects acute/right/obtuse angles to score
   signs. Handles affine offsets through displacements or augmentation.
7. **Algorithm:** zero initialization, updates on nonpositive signed scores,
   complete scans, termination after an update-free pass, and pseudocode.
8. **Update mechanism:** proves that the updated point's signed score increases
   by its squared norm. Other points can get worse and one step need not fix
   the triggering point. Paired diagrams use input `(1,1)` and signed-score
   improvement from −3 to −1.
9. **Convergence setup:** finite strictly separable sample, unit separating
   normal, common input rescaling, and scaling the entire augmented vector.
10. **Proof idea and margin:** progress toward a fixed separator versus growth
    of the weight norm; a positive minimum margin follows from finite strict separation.
11. **Finite-update proof:** each update adds at least the margin to the separator
    projection and at most 1 to squared norm. Starting from zero, Cauchy–Schwarz
    yields at most `1/γ²` updates in the normalized setting.
12. **Interpretation:** updates need not improve the separator angle individually;
    the general upper bound depends on `(R/γ)²`, not dimension alone or an exact
    prediction of runtime.

**Status:** the algorithm and its convergence proof are now written. This is no
longer merely an assumptions section or a convergence setup in progress.
The numbered contents conceal that development because everything remains in 5.4.

### Chapter 6 — k-Nearest Neighbors

[Source](chapters/06-nearest-neighbors.tex)

**Role:** analyze a local method, including the distinction between having a
nearest observation and having a useful, genuinely local observation.

#### 6.1 The Prediction Rule

[Source, line 8](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/06-nearest-neighbors.tex#L8)

- Local-similarity premise and a three-neighbor voting example with a diagram.
- Defines neighbor indices, ordering by distance, mode/vote-count prediction,
  and keeping repeated observations as separate votes.
- Distinguishes equal-distance ties from equal-vote ties.

#### 6.2 Choosing a Distance Metric

[Source, line 94](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/06-nearest-neighbors.tex#L94)

- Explains why the metric must reflect label-relevant similarity.
- Defines Minkowski distances and Manhattan, Euclidean, and Chebyshev cases.
- Derives the limiting maximum-coordinate distance by a squeeze inequality.
- Works the same two points to give distances 7, 5, and 4.

#### 6.3 The Asymptotic Error of 1-NN

[Source, line 155](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/06-nearest-neighbors.tex#L155)

- States i.i.d., support, continuity, and input-only neighbor-selection assumptions.
- Uses shrinking empty-ball probabilities to show that nearest-input distance
  tends to zero almost surely.
- Keeps the neighbor label random even when its input gets close.
- Derives binary limiting conditional error `2p(1−p)`, versus Bayes error
  `min(p,1−p)`; for `p=0.8`, the errors are 0.32 and 0.2.
- Establishes the pointwise and averaged factor-of-two bounds under the stated
  assumptions, then raises the finite-sample locality question.

**Coverage limit:** this is a binary 1-NN argument, not a general theorem that
fixed-k nearest neighbors achieve Bayes error.

#### 6.4 The Curse of Dimensionality

[Source, line 248](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/06-nearest-neighbors.tex#L248)

- Distinguishes nearest-point ranking from small distance and introduces the
  kth-neighbor radius and locally similar conditional label probabilities.
- Under a uniform-cube model, derives exact mass `ℓᵈ` and expected count `nℓᵈ`
  using indicators; observed counts need not equal their expectations.
- Uses expected counts heuristically to obtain width `(k/n)^(1/d)` and the
  exponential data requirement for fixed local width; includes numerical tables.
- Explains why 90% of every coordinate gives `0.9ᵈ` of the volume, with a
  shaded-square diagram and a logarithmic-volume plot.
- Carefully separates exact fixed-region calculations from random k-NN
  neighborhood geometry, and cube width from Euclidean or sup-norm radius.
- Limits the conclusion: geometry alone does not prove uninformative labels
  in every high-dimensional problem.

#### 6.5 Intrinsic Dimension and Local Structure

[Source, line 447](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/06-nearest-neighbors.tex#L447)

- Defines ambient and intrinsic dimensions.
- Uses a plane, sphere, and formal manifold definition to distinguish flat
  subspace structure from locally Euclidean curved structure.
- Explains local mass scaling like `r²` for regular surface-supported data
  in a high-dimensional ambient space, under density/regularity assumptions.
- Uses face images as a qualified illustration rather than asserting a known
  smooth-manifold model of every face image.
- Connects dimensionality reduction to preserving predictive structure; low
  intrinsic dimension alone neither is required to run k-NN nor guarantees success.

#### 6.6 Prediction Cost

[Source, line 517](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/06-nearest-neighbors.tex#L517)

- Stores training examples and computes all distances at `O(nd)` cost per query,
  before neighbor selection and voting.
- Compares this with `O(d)` trained linear prediction.
- Separates computational search cost from statistical sparsity and explains
  why adding data can help one while making the other more expensive.

### Chapter 7 — Clustering and Unsupervised Learning

[Source](chapters/07-clustering.tex)

**Role:** formulate Euclidean clustering and explain why its alternating
updates improve a common objective.

#### 7.1 k-means clustering

[Source, line 16](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/07-clustering.tex#L16)

- Introduces unlabeled observations and the dependence of “useful structure”
  on the chosen geometry; a partition need not represent meaningful natural groups.
- Defines nonempty clusters as a partition of observation indices.
- Defines normalized within-cluster pairwise dispersion and cluster centroids.
- States and proves equality between pairwise dispersion and the sum of squared
  distances to centroids.
- The proof deliberately expands the three double sums, including explicit
  three-point examples, repeated-index counts, dummy-index renaming, and
  bilinear factorization.
- Extracts reusable summation rules and the centroid balance property.
- Separates the global partition objective from local-search solutions.

**Structural issue:** the objective equivalence is central, but the detailed
double-sum tutorial is much longer than the introductory algorithm discussion.
It could become a clearly titled supporting derivation without being discarded.

#### 7.2 Why Lloyd's updates do not increase the objective

[Source, line 220](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/07-clustering.tex#L220)

- Introduces a joint objective in assignments and arbitrary centers.
- Shows nearest-center reassignment cannot increase any point's contribution.
- Proves that a fixed cluster's mean uniquely minimizes its squared-distance
  objective, using centering and cancellation of the cross term.
- Combines assignment and centroid inequalities to establish nonincreasing
  objective values across iterations.
- Notes ties, delegates empty-cluster handling, and does not infer global
  optimality. Connects the centering identity to mechanics and squared-error regression.

**Coverage limit:** the descent argument is developed; initialization choices,
an explicit empty-cluster policy, and a separate finite-termination argument
are not developed here.

### Chapter 8 — Principal Component Analysis

[Source](chapters/08-pca.tex)

**Role at present:** assemble linear algebra and second-moment geometry that
will support PCA, rather than derive PCA itself.

#### 8.1 Stretching and invariant directions

[Source, line 11](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/08-pca.tex#L11)

- Studies diagonal stretching/compression matrices, their action on vectors,
  and why anisotropic scaling changes generic directions without being a rigid rotation.
- Introduces eigenvectors through invariant lines, including positive,
  negative, and zero eigenvalues.

#### 8.2 Eigenvectors and changes of basis

[Source, line 86](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/08-pca.tex#L86)

- Restates the eigenvector relation in the general square-matrix setting.
- Distinguishes a general eigenbasis from an orthonormal eigenbasis and records
  `PΛP⁻¹` versus the special transpose-inverse case.
- Derives orthogonality from orthonormal columns and discusses lengths, angles,
  rotations, reflections, and reversing a rotation by transposition.

#### 8.3 Stretching in a rotated basis

[Source, line 133](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/08-pca.tex#L133)

- Computes a 45-degree rotation of `diag(2,1)` to a symmetric non-diagonal matrix.
- Explains the three operations: change coordinates, stretch, return.
- Recovers the eigenvectors as columns of the rotation matrix.
- States the spectral theorem for real symmetric matrices as motivation,
  explicitly deferring its proof to systematic linear algebra study.

#### 8.4 Variance and covariance

[Source, line 195](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/08-pca.tex#L195)

- Defines empirical means and variances with normalization `1/m`.
- Defines empirical covariance and explains why marginal variances alone do
  not capture a cloud's orientation.
- Discusses covariance sign, units, correlation, and why zero covariance is
  not in general independence.

#### 8.5 Gaussian motivation

[Source, line 236](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/08-pca.tex#L236)

- Records the univariate Gaussian density and the mean/covariance description
  of its multivariate analogue.
- Qualifies that arbitrary distributions are not determined by two moments.
- Explains that PCA does not require a Gaussian assumption and points toward
  the symmetric covariance matrix as the essential object.

**Not yet present:** the actual principal-direction optimization, a centered
data-to-covariance construction for the PCA procedure, projection onto selected
components, a reconstruction-error formulation, explained variance, or an SVD
connection. The earlier population identity `Var(aᵀX)=aᵀΣa` is available in
2.3 but has not yet been connected here to a PCA derivation.

### Chapter 9 — Naive Bayes

[Source](chapters/09-naive-bayes.tex)

#### 9.1 Estimating Class Probabilities by Counting

[Source, line 7](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/09-naive-bayes.tex#L7)

- Assumes i.i.d. discrete input–label observations and factors their joint
  sample likelihood across observations.
- Recalls empirical probabilities from the earlier coin and empirical-law discussion.
- Writes indicator estimators for class priors, input masses, and joint masses.
- Derives empirical conditional probabilities as an exact ratio within the
  empirical distribution, explaining both hats and the positive-count requirement.
- Interprets the result as restricting to matching feature vectors and counting
  their labels; ends with the difficulty of many feature combinations.

**Not yet present:** feature-wise conditional independence given the class,
factorization of the class-conditional feature distribution, a fitted Naive
Bayes decision rule, or method-specific smoothing and variants. Factoring
likelihood across independent observations is not yet the “naive” assumption
about features within an observation.

## 3. Duplication and overlap register

“Consolidate” below means choose one full treatment and retain the useful local
application or short recap. It does not mean deleting all appearances of an idea.

| Topic and locations | Assessment | Suggested treatment |
| --- | --- | --- |
| **Risk definitions:** [1.4](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/01-supervised-learning.tex#L308), its [test-loss discussion](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/01-supervised-learning.tex#L417), [3.2](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/03-decision-theory.tex#L52), [3.6](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/03-decision-theory.tex#L539) | Strong consolidation candidate. The expected-risk and sample-average formulas are introduced more than once, including within 1.4 itself. | Keep formal definitions together in the decision/learning objective treatment. Let evaluation refer to them, retaining its independent-test justification and leakage examples. |
| **Input/output and joint-law setup:** [1.1](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/01-supervised-learning.tex#L5), [2.1](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/02-probability-and-inference.tex#L8), [3.1](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/03-decision-theory.tex#L11) | Partial duplication. The learning context, probability notation, and known-law benchmark differ, but the definitions restart. | Give each a distinct role: learning problem, probability foundation, then a short known-distribution decision setup. Preserve the general measure formulation somewhere. |
| **Bayes normalization:** [2.5](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/02-probability-and-inference.tex#L286), [2.7 prior/posterior discussion](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/02-probability-and-inference.tex#L621), [two coins](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/02-probability-and-inference.tex#L685), [3.5](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/03-decision-theory.tex#L492) | Repeated mechanism with worthwhile applications. | Explain normalization fully once. Retain the machine example and parameter-inference example as distinct applications; shorten repeated explanations of why the denominator is constant. |
| **Empirical counting:** [2.4](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/02-probability-and-inference.tex#L176), [2.7](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/02-probability-and-inference.tex#L415), [9.1](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/09-naive-bayes.tex#L7) | Related, not interchangeable. One is a table identity; one constructs the empirical law/MLE; one applies conditional counting to classification. | Keep the empirical-law definition in one place. In Naive Bayes, retain the conditional-count ratio and sparsity motivation, with a short reference instead of retelling the coin example. |
| **Hyperplane distance:** [5.1 intuition](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/05-linear-classification.tex#L111), [5.3](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/05-linear-classification.tex#L256) | Local consolidation candidate. Both explain invariance under movement parallel to the boundary. | Bring intuition and formal distance proof together. Retain both the dimensional-extension example and the explicit closest-point construction. |
| **Linear versus k-NN prediction cost:** [5.4 cost remark](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/05-linear-classification.tex#L587), [6.6](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/06-nearest-neighbors.tex#L517) | The same asymptotic comparison is repeated almost directly. | Give each method its own cost once and make one brief cross-reference for the comparison. Keep the distinction between statistical locality and computation. |
| **Intercept formula:** [4.2](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/04-linear-regression.tex#L50), [4.4](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/04-linear-regression.tex#L252) | Formula repeated, interpretation extended. | Integrate fixed-slope minimization and the rotating-line explanation into the scalar derivation, or explicitly label 4.4 as its geometric consequence. |
| **Matrix normal equations:** [4.3 preview](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/04-linear-regression.tex#L240), [4.6](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/04-linear-regression.tex#L474) | Preview followed by full treatment, not competing derivations. | Keep a short forward pointer in the scalar geometry section; let the full derivation live with matrix least squares. |
| **Fitted graph geometry:** [4.6](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/04-linear-regression.tex#L546), [5.2](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/05-linear-classification.tex#L142) | Shared setup with different conclusions. | Retain the model graph in regression and the threshold slice/boundary in classification. Reduce the repeated introduction of the same affine plane. |
| **Bias augmentation:** [4.6](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/04-linear-regression.tex#L419), [5.4](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/05-linear-classification.tex#L451) | Shared algebra; the slice geometry is a genuine addition. | Recall the algebra briefly in classification, then keep the geometric example. Note that regression uses a leading 1 and classification a trailing 1; both are valid conventions. |
| **Covariance and means:** [2.3](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/02-probability-and-inference.tex#L143), [4.1–4.2](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/04-linear-regression.tex#L25), [8.4](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/08-pca.tex#L195) | Population versus empirical quantities, with different applications. | Share the foundation and label the empirical/population distinction. Preserve the regression coefficient interpretation and point-cloud/correlation explanation. |
| **Eigenvectors:** [8.1](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/08-pca.tex#L65), [8.2](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/08-pca.tex#L86) | Short local redefinition after motivation. | Let the diagonal examples motivate a single general definition, then move directly to eigenbases and orthogonality. |
| **Good training fit versus generalization:** [1.2](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/01-supervised-learning.tex#L203), [1.4](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/01-supervised-learning.tex#L350), [3.6](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/03-decision-theory.tex#L617) | Useful recurrence, with some repeated warnings. | Keep the introductory warning, practical validation example, and formal memorization counterexample. Avoid adding a fresh general explanation after each. |
| **A mean minimizes squared deviations:** [3.3](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/03-decision-theory.tex#L308), [4.4](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/04-linear-regression.tex#L252), [7.2](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/07-clustering.tex#L250) | A shared mathematical mechanism, not disposable duplication. | Cross-link population prediction, fixed-slope fitting, and cluster centering; keep their specialized hypotheses and conclusions. |
| **Maximum/minimum versus argmax/argmin:** [3.4](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/03-decision-theory.tex#L459), [3.6](https://github.com/ec1971/math-notes/blob/06468f8829099436146838e3c033119815324ee7/ai/chapters/03-decision-theory.tex#L595), MLE/MAP in 2.7 | Repeated notation lesson in different optimization domains. | One general notation remark can carry the distinction, with concise local reminders. Preserve the examples of a label, a scalar parameter, and a whole function being optimized. |

## 4. Related ideas that should remain distinct

### Three different geometric spaces

| Object | Space | What it explains |
| --- | --- | --- |
| Least-squares prediction vectors and residuals | Observation space, one coordinate per recorded output | Orthogonal projection onto the design matrix's column space |
| A fitted regression graph | Input–output space, one output coordinate added to the features | The shape and additive effects of an affine prediction function |
| A classifier's boundary | Input space, or its explicitly augmented representation | Which inputs receive which predicted labels |

The notes repeatedly clarify these distinctions because they are easy to
confuse. Consolidation must not collapse them into a single “hyperplane story.”

### Other distinctions worth protecting

- **Sparse, high-dimensional, and low-intrinsic-dimensional** describe different
  properties. A vector can have many available coordinates, few nonzero entries,
  and still participate in data with a separate geometric dimension.
- **Pairwise distance, normal distance to a boundary, and neighborhood probability
  mass** answer different questions. Chapters 5 and 6 need each other's references,
  not one combined claim about all distances becoming large.
- **Fixed-rule risk, empirical risk on random data, and population risk of a learned
  rule** have different sources of randomness. These are among the strongest
  explanatory details in Chapters 1 and 3.
- **Bayes-optimal classification** is an optimality statement under a true label
  distribution. **Bayesian parameter inference** is a way to represent and update
  uncertainty about unknown parameters. The shared name does not make them one topic.
- **MLE, MAP, and posterior prediction** are different operations. The Beta MAP
  formula uses offsets `α−1, β−1`; the posterior predictive formula uses `α, β`.
  Their relation to smoothing should be explained without conflating the estimands.
- **Sampling noise in labels** survives arbitrarily close 1-NN inputs. Its analysis
  is an application of aleatoric uncertainty, not a second derivation of Bayes' rule.
- **Empirical conditional probability at a repeated feature vector** is meaningful
  in the discrete counting example. It is not yet a solution for unseen feature
  combinations or continuous inputs.

## 5. Coverage limits, unfinished work, and stale descriptions

| Item | Current evidence | What the outline should say |
| --- | --- | --- |
| Perceptron | Algorithm, update explanation, and finite-update proof are all in Chapter 5. | Treat as developed written material, without inferring independent mastery. |
| PCA | Eigenbasis and covariance preparation only. | Mark as a chapter in development; do not describe principal-component fitting as already covered. |
| Naive Bayes | Direct empirical counting only. | Mark the model/classifier as the next unwritten step. |
| Absolute-loss optimum | Median property is stated and an explicit TODO requests its derivation. | Statement recorded; proof pending. |
| Hidden-input uncertainty | Explanation is substantial, but a TODO and scratch question remain. | Do not automatically mark the question resolved because relevant exposition exists. |
| Beta calculations | Posterior kernel and MAP are developed; normalization and mean are not derived. | Distinguish a derivation present in the notes from a formula used in the notes. |
| Spectral theorem | Stated with an explicit deferral of proof. | An intentional dependency, not evidence that PCA has been fully derived. |
| k-means | Descent of the objective is shown; ties/empty clusters receive caveats. | Do not replace “nonincreasing objective” by a claim of global optimality or an unwritten termination proof. |
| Numerical examples | Regression arithmetic and illustrative model/error comparisons are recorded. | Do not describe them as completed computational experiments or empirical performance results. |

The [AI README](README.md) has fallen behind the chapter sources:

- Its chapter map stops at Chapter 6; Chapters 7–9 are now included by `main.tex`.
- It describes the perceptron algorithm and analysis as remaining to be developed,
  even though both are present.
- Its probability summary does not reflect the now substantial MLE, smoothing,
  prior/posterior, Beta, MAP, and posterior-prediction material.

There are also small continuity issues inside the sources:

- Chapter 2 says formal Bayesian inference can be developed separately, then
  proceeds to develop it. Later it promises specific priors separately and
  immediately introduces a Beta prior.
- The covariance link in the scalar least-squares derivation is phrased as future
  study although covariance already occurs earlier in the document.
- The Naive Bayes chapter's final promise really is unfinished: the modeling
  assumption it announces does not appear later in that file.
- The perceptron source banner names “Assumptions,” but the material now spans
  the algorithm and convergence argument as well. Attribution scope should be
  checked when the section is next edited; external source verification was not
  part of this inventory.

## 6. A clearer navigation outline using only existing material

The following is an editorial proposal, not a reorganization already performed.
It keeps the current nine broad chapters. Entries marked “pending” expose an
existing gap; they do not propose filling it without further study.

1. **Supervised learning and evaluation**
   - Examples, tasks, and sampling assumptions.
   - Feature representations and information loss.
   - Hypothesis classes; training versus prediction.
   - Generalization and train/validation/test decisions.
   - Independent-test risk estimation and practical split design.
2. **Probability and statistical inference**
   - Random variables, laws, PMFs, and densities.
   - Marginalization, conditional probability, product rule, and Bayes' rule.
   - Conditional expectation and total expectation.
   - Covariance and linear combinations.
   - Conditional independence.
   - Empirical distributions and maximum likelihood.
   - Smoothing and prior information.
   - Bayesian inference and Beta updating.
   - MAP versus posterior prediction.
3. **Decision theory and learning objectives**
   - Known-distribution benchmark, loss, and population risk.
   - Optimal regression under squared loss; finite example and general proof.
   - Bayes-optimal classification.
   - Empirical risk, ERM, and memorization.
   - Epistemic/aleatoric uncertainty and information available at prediction time.
   - Generative/discriminative modeling as a bridge to probabilistic classifiers.
4. **Linear regression**
   - Scalar least squares, including fixed-slope intercept minimization.
   - Normal equations, global optimality, and degenerate data.
   - Projection geometry and the mean-point interpretation.
   - Scalar numerical verification.
   - Matrix model, design matrix, fitting, and rank.
   - Worked shapes/residual example.
   - Fitted-rule geometry and new-input prediction.
5. **Linear classification and the perceptron**
   - Hyperplanes, orientation, and perpendicular distance.
   - Thresholding a regression score.
   - Separability and bias augmentation.
   - The update algorithm and its geometry.
   - Margin and convergence proof.
   - Prediction cost and limits of the high-dimensional intuition.
6. **Nearest neighbors**
   - Rule, metrics, ties, and indexed observations.
   - Binary 1-NN asymptotic error.
   - Finite-sample locality and dimensionality.
   - Intrinsic structure and prediction cost.
7. **Clustering and k-means**
   - Objective, partitions, and centroids.
   - Pairwise/centroid equivalence.
   - Supporting double-sum derivation, retained as a clearly identified explanation.
   - Lloyd updates and their monotonicity.
8. **PCA: foundations and development**
   - Eigenvectors and orthogonal changes of basis.
   - Rotated stretching example and symmetric matrices.
   - Empirical covariance, correlation, and Gaussian motivation.
   - Principal-direction objective and projection procedure: pending.
9. **Naive Bayes: foundations and development**
   - Estimating class probabilities and direct conditionals by counting.
   - Feature sparsity and the need for a structural model.
   - Conditional-independence factorization and the classifier: pending.

If Chapter 2 continues growing, its estimation/Bayesian half already has a
coherent independent subject and could eventually become its own chapter.
The immediate improvement is to expose those concepts as real subsections;
a split is not necessary just to make the present contents navigable.

## 7. Suggested editing order

1. **Repair navigation first:** expose the hidden estimation, matrix-regression,
   and perceptron structure; describe PCA and Naive Bayes honestly as developing
   chapters; refresh the README's content map.
2. **Assign a home to shared definitions:** probability notation in Chapter 2;
   risk and decision objectives in Chapter 3; application-specific recaps elsewhere.
3. **Consolidate the clearest repeated explanations:** risk formulas, common
   Bayes denominators, repeated cost comparison, and the local hyperplane-distance
   recap. Retain distinctive examples and mathematical caveats.
4. **Improve links between related arguments:** squared-error centering across
   decision theory/regression/clustering; empirical versus population covariance;
   empirical laws as the basis for conditional counting; representation and
   intrinsic geometry as motivation for dimensionality reduction.
5. **Handle unfinished mathematics separately:** an editorial cleanup should not
   silently complete PCA, Naive Bayes, or the explicitly open study questions.

This sequence preserves the detailed explanations while making their ownership,
dependencies, and level of completion visible.
