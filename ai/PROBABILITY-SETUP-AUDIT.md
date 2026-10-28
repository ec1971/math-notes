# Probability setups and notation: audit and editorial recommendation

Prepared for Jingchao Liu · 28 October 2026

**Recommendation:** retain the explicit setup in §1.1, give the general
probability notation one authoritative treatment in §2.1, and make later
introductions explain what changes: the distribution, the information being
conditioned on, the source of randomness, or the variable being optimized.
Do not replace the repeated setups with a blanket assumption that every
chapter and exercise uses i.i.d. supervised observations.

**Scope:** all nine chapter sources and the text of the current 75-page AI
PDF were inspected for introductions of observations, random variables,
distributions, conditioning, fixed quantities, and optimization variables.
The major repeated openings were also checked in the rendered PDF. This is
an exposition and notation audit, not a complete verification of every
mathematical result or external attribution. No chapter text, exercise, or
editing instruction has been changed by this audit.

**Snapshot:** source commit `654059006789326b9d67eb83e05fb0d610e280c3`;
the working tree was clean when the audit began. PDF SHA-256:
`00d55b312e73b6bc282ebd265194282958b26a9a5876ccf82c5719e293da426e`.
Page numbers below are the PDF's printed page numbers. Source links point
to this commit so that later editing does not change their meaning.

## 1. What is repetitive, and what should remain explicit

The opening in the screenshot is doing useful work: it establishes the
input–label pair, the observed sample, the population law, and the sampling
assumption. It should remain the principal applied introduction. The
strongest candidates for shortening occur **after** this introduction:

- **§3.1, p. 27:** introduces input and output random variables, realized
  values, joint distributions, and marginals again. Its genuinely new
  premise is that the population law is treated as **known**.
- **§9.1, p. 73:** starts again with a dataset and an unknown joint law,
  then recalls the coin frequency estimator before applying empirical
  probabilities. Its genuinely new restriction is **discrete features and
  labels**, followed by the failure of counting exact feature matches.
- **§§1.5–1.6, pp. 10–13, and §§3.2, 3.5, pp. 27–33:** repeatedly contrast
  empirical averages and population expectations. The full second
  explanation in §1.6 adds less than its proof, which is worth keeping.
- **§2.1 and the end of §2.3, pp. 16, 18:** explain Bishop's uppercase
  shorthand twice. The two passages contain complementary details, but
  could form one explanation with a short later reference.

Other explicit passages should stay. A learned predictor being random
across training samples is different from a fixed rule evaluated on a
fresh observation. Conditioning on an input is different from conditioning
on the training data. Giving a parameter a prior is a new model, not a
restatement that uppercase letters denote random variables.

The editorial question should be **“what distinction is this sentence
needed to establish here?”**, rather than “have these symbols appeared
before?” Reusing a formula in a new derivation can be helpful; reintroducing
its entire vocabulary usually is not.

## 2. A consistent approach that preserves the detail

### Give each explanation a primary home

| Explanation | Primary home | What later sections should supply |
| --- | --- | --- |
| Supervised observations, input and label spaces, observed values, sampling law | §1.1 | The local task, label encoding, or additional sampling assumptions |
| Probability space, random variable, law, PMF/density, joint and conditional laws, notation conventions | §2.1 | The applicable support, positivity, integrability, or moment condition |
| Empirical distribution and counting | §2.7 | Which event or conditional event is being counted |
| Fixed parameter, likelihood, and the distinction between a sequence and its count | §2.8 | A new likelihood family or an actual change in the statistical model |
| Random parameter, prior, posterior | §2.10 | A particular prior and which quantities are conditionally independent |
| Loss and population risk | §3.2 | The chosen loss or prediction class; §1.5 retains a short advance definition for evaluation |
| Empirical risk, learned rule, and randomness through the training data | §3.5 | Whether the trained rule is being held fixed or averaged over |
| Test-set independence and the risk-estimation argument | §1.6 | Any distribution shift, dependence, or adaptive reuse that invalidates that argument |

This does not require a new preliminary chapter, a large glossary, or
moving probability theory ahead of the introductory learning chapter.
The applied setup and the formal probability reference have different
purposes. A short advance definition in Chapter 1 is reasonable when its
formal development belongs in Chapter 3.

### Use short reminders at ordinary re-entry points

At a chapter opening, one or two sentences can recover the relevant
notation and identify the new premise. Within a continuous argument, a
phrase such as “for this fixed input” or “with the observed data held
fixed” often suffices. Add a cross-reference when it helps a reader recover
an earlier definition; avoid references on every line or forcing a reader
to turn back merely to identify a symbol.

Use a full local setup when the model or mathematical question changes.
In particular, state assumptions beside a theorem or proof that uses them,
even if they occurred earlier. A theorem should not hide its i.i.d.,
support, continuity, or moment conditions behind “the usual setup.”

### Direct explicitness toward the argument

Retain sentences that answer one of these questions:

1. What is being drawn, and from which distribution?
2. What has been observed or conditioned on?
3. What randomness remains after that conditioning?
4. What is held fixed, and what is being varied or optimized?

These are editorial checks, not a four-part template to insert before
every example. Use ordinary mathematical prose. The finite conditional-risk
example in §3.3 is a good place for a detailed explanation; the next proof
can use that understanding without repeating the whole introduction.

## 3. Passage-by-passage register

“Keep” means the local setup serves a distinct purpose. “Shorten” means
replace a repeated introduction with a reminder while retaining its
mathematical content. “Consolidate” means give complementary explanations
one location, not discard one of them. Exercise setups are catalogued
separately below.

### Chapter 1 — Supervised Learning and Evaluation

| Location and source | What is introduced or restated | Recommendation |
| --- | --- | --- |
| §1.1, p. 4, [lines 11–38](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L11) | Observed pairs, spaces, unknown joint law, random pairs, realizations, and the i.i.d. modeling assumption | **Keep as the main applied setup.** Prefer an indexed sample rather than a literal set, as explained in §4 below. |
| §1.2, pp. 5–6, [lines 112–202](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L112) | Raw object versus feature vector; patient, text, and image encodings | **Keep.** This is a change of representation, not another introduction to probability. The distinction between a coordinate and a whole observation matters. |
| §1.3, pp. 7–8, [lines 264–319](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L264) | A class of functions, a selected function, and concrete parameter choices | **Keep.** These distinguish a hypothesis class from its members; no probability-space recap is needed. |
| §1.4, p. 9, [lines 420–460](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L420) | Learning from a sample, predicting on a new input, and a fresh independent pair from the same law | **Keep the training/prediction distinction; shorten the repeated sampling explanation.** Preserve the warning about distribution change. |
| §1.5, p. 10, [lines 503–537](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L503) | Empirical and population risk; training, validation, and test subsets | **Keep a compact advance definition.** The split names and their decision-making roles are new. Let Chapter 3 carry the full general definitions. |
| §1.6, p. 12, [lines 647–668](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L647) | Re-displays test risk and population risk and explains average versus expectation again | **Shorten.** Specialize the earlier empirical-risk notation to the test sample; refer to its target risk without another full tutorial. |
| §1.6, pp. 12–13, [lines 670–695](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L670) | Fixed predictor, random test losses, observed loss values, unbiasedness and convergence | **Keep the proof and clarify its scope.** Explain how a predictor selected from training/validation is held fixed relative to an independent test set. Equal observed losses are not required. |
| §1.6, pp. 13–14, [lines 730–751](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L730) | Duplicate records, temporal splitting, and a changed future distribution | **Keep.** These are exceptions to the earlier evaluation assumptions, not redundant versions of them. |

### Chapter 2 — Probability and Statistical Inference

| Location and source | What is introduced or restated | Recommendation |
| --- | --- | --- |
| §2.1, p. 15, [lines 11–42, 60–75](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/02-probability-and-inference.tex#L11) | Probability space, random variable versus value/event, law versus PMF, joint and conditional PMFs | **Keep as the formal reference.** Bring the general joint/marginal measure definition currently in §3.1 here, and identify the supervised law as a joint law. This material is more general than input/label notation. |
| §2.1, p. 15, [lines 44–58](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/02-probability-and-inference.tex#L44) | A single biased coin encoded as a real-valued random variable | **Keep.** This illustrates the definition of a random variable; it is not the later unknown-bias inference problem. |
| §2.1 and §2.3, pp. 16, 18, [lines 77–89 and 257–273](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/02-probability-and-inference.tex#L77) | Bishop's distribution shorthand, literal function evaluation, and summing over values | **Consolidate in §2.1.** Retain both the distinction involving `p_X(X)` and the translation of the symbolic sum/product/Bayes identities. A short later reference is enough. |
| §2.1, p. 16, [lines 91–100](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/02-probability-and-inference.tex#L91) | Densities versus point probabilities and sums versus integrals | **Keep.** This is an essential change in interpretation, particularly for later continuous features. |
| §2.2, pp. 16–17, [lines 104–166](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/02-probability-and-inference.tex#L104) | Finite support values, trial counts, empirical frequencies, and the sum rule | **Keep the count construction and example.** A brief “for finite-valued variables” can replace a new general RV introduction. Here support indices enumerate possible values, not training observations. |
| §2.3, pp. 17–18, [lines 183–255](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/02-probability-and-inference.tex#L183) | Product/Bayes identities; positive conditioning events; weights and normalization; machine/test example | **Keep.** Support and positivity conditions are real hypotheses. The numerical machine example defines a new local model and should retain its priors and likelihoods. |
| §2.4, pp. 18–19, [lines 278–312](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/02-probability-and-inference.tex#L278) | Integrable function of a random pair; fixed-input and outer averages | **Keep.** The generic variables and integrability condition introduce a new result. Preserve the explanation of the inner and outer expectations. |
| §2.5, p. 19, [lines 317–340](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/02-probability-and-inference.tex#L317) | Finite second moments, a random vector, its mean, and coordinate covariances | **Keep.** This is the home for population covariance; clarify that the subscripts on coordinates differ from sample indices elsewhere. |
| §2.6, pp. 19–20, [lines 351–405](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/02-probability-and-inference.tex#L351) | Events representing shared causes, conditional independence, and positive denominators | **Keep.** Events are not a repetition of the supervised input/label setup. Preserve the intuition and the cases where a conditional ratio is undefined. |
| §2.7, pp. 20–21, [lines 417–459](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/02-probability-and-inference.tex#L417) | Ordered coin observations, toss variables, realized counts, empirical distribution | **Keep one complete coin-data setup.** The empirical distribution must retain repeated observations. It exists for any observed sample; i.i.d. sampling concerns its statistical interpretation, not the counting identity. |
| §2.8, pp. 21–22, [lines 467–507](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/02-probability-and-inference.tex#L467) | The same coin model, first named `p`, then `theta`; random count versus realized count; sequence versus count likelihood | **Consolidate the repeated model introduction.** Use one parameter name. Keep the change to viewing likelihood as a function of a fixed parameter and the sequence/count distinction. |
| §2.9, pp. 22–23, [lines 577–605](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/02-probability-and-inference.tex#L577) | A small all-heads sample and imaginary counts | **Keep.** The smaller sample and pseudocounts have a distinct purpose. Identify the example as a new small sample without restarting the whole sampling story. |
| §2.10, pp. 23–24, [lines 614–671](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/02-probability-and-inference.tex#L614) | Fixed unknown parameter becomes a random parameter with a prior; posterior after observing data | **Keep the model change in full.** Consolidate the repeated interpretive prose and role table. Preserve the insight that putting a distribution on a parameter is a modeling choice, not a mathematical prohibition. |
| §2.10, p. 24, [lines 675–711](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/02-probability-and-inference.tex#L675) | A discrete two-coin prior and a two-toss dataset | **Keep as a separate example.** Specify independence of tosses conditional on the selected coin; do not silently inherit unconditional independence from the fixed-parameter model. |
| §2.11, pp. 24–25, [lines 717–755](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/02-probability-and-inference.tex#L717) | Continuous Beta prior; likelihood repeated; `D` changes to the observed head count | **Keep the prior and posterior calculation; shorten the likelihood recap.** Stabilize what `D` denotes rather than changing its meaning inside a continuing example. |
| §2.12, pp. 25–26, [lines 761–811](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/02-probability-and-inference.tex#L761) | Optimization over the existing posterior; fixed-prior comparisons | **Mostly keep.** This already reuses the model rather than starting again. Retain the interior-mode conditions and boundary caveats. |
| §2.13, p. 26, [lines 851–884](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/02-probability-and-inference.tex#L851) | A future toss or new supervised label, conditional independence given the parameter, averaging over its posterior | **Keep the new conditioning structure.** Name the future observation explicitly and identify `H_next` as the next-heads event. Use a new-label subscript in the supervised version if needed; avoid another generic definition of `X,Y`. |

### Chapter 3 — Decision Theory and Learning Objectives

| Location and source | What is introduced or restated | Recommendation |
| --- | --- | --- |
| §3.1, p. 27, [lines 14–34](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/03-decision-theory.tex#L14) | Input/label RVs, spaces, a realized BLUE/ORANGE example, joint law, and measurability | **Shorten substantially.** Keep “treat the law as known” and measurability. The concrete realized-value example can be placed with the original setup/notation explanation, preserving its information. |
| §3.1, p. 27, [lines 36–50](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/03-decision-theory.tex#L36) | General joint and marginal measures on sets | **Move to §2.1, not simply delete.** Chapter 2 currently gives a joint PMF, so this set-level definition contains additional formal content. |
| §3.2, pp. 27–28, [lines 70–104](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/03-decision-theory.tex#L70) | Fixed rule, random loss, deterministic risk functional, expectation/integral | **Keep as the main risk treatment.** Its role is more precise than the evaluation preview. Keep the loss-order convention and integrability. |
| §3.3, pp. 28–29, [lines 135–165](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/03-decision-theory.tex#L135) | Squared risk called EPE; conditional and marginal averaging | **Shorten the repeated generic description of risk, keep the conditioning mechanism.** Identify EPE as the squared-loss instance of the already defined risk. |
| §3.3.1, pp. 29–30, [lines 171–231](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/03-decision-theory.tex#L171) | A completely specified finite input/output law; evaluating a fixed rule | **Keep the full numerical setup.** It makes conditional versus joint averaging concrete. Later clauses need only state which quantities the conditioning fixes. |
| §3.3.1, p. 30, [lines 254–305](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/03-decision-theory.tex#L254) | The law stays fixed, but the rule's predictions become optimization variables | **Keep.** This is a substantive change in the question, and explains why pointwise optimization is possible. |
| §3.3.2, pp. 30–31, [lines 313–341](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/03-decision-theory.tex#L313) | Conditional mean, finite second moment, fixed input, variable candidate prediction | **Shorten the proof's repeated preamble after the proposition.** Keep the moment hypothesis in the statement and the fixed-input/variable-prediction distinction where it explains the expansion and vanishing cross term. |
| §3.4, p. 32, [lines 450–477](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/03-decision-theory.tex#L450) | Random input/label again; uppercase/lowercase explanation; candidate label versus its probability | **Shorten the general RV reminder.** Keep finite labels, zero-one loss, fixed input, candidate class, and the `max` versus `argmax` example. Those are the new decision objects. |
| §3.5, pp. 32–33, [lines 499–517](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/03-decision-theory.tex#L499) | Indexed training sample and empirical risk; learned rule random through the sample | **Keep the formal definition and the random-rule distinction.** Use the existing sample convention rather than re-explaining observation roles. |
| §3.5, p. 33, [lines 574–590](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/03-decision-theory.tex#L574) | Distinct inputs, arbitrary labels, and a default label for memorization | **Keep the general counterexample or connect it briefly to the §1.4 exercise.** Its arbitrary-label formulation is not identical to the exercise's constant-label population; do not discard that generality as duplication. |
| §3.6, p. 34, [lines 640–651](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/03-decision-theory.tex#L640) | Known fair-coin probabilities but an unknown future outcome | **Keep.** The point is outcome uncertainty despite known probabilities, not re-estimation of the coin bias. |
| §3.6, p. 35, [lines 675–704](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/03-decision-theory.tex#L675) | Two input coordinates, Gaussian noise, and an unobserved coordinate | **Keep the local mechanism.** These subscripts denote coordinates, not sample indices. The current qualitative example does not specify a full law for the inputs/noise; supply one only if later calculations require it. |
| §3.7, pp. 35–36, [lines 713–747](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/03-decision-theory.tex#L713) | Return to an unknown law; direct conditional modeling versus class prior and feature likelihood | **Keep the modeling distinction; shorten the repeated benchmark recap.** Bayes' identity here connects modeling choices. Chapter 9 should focus on its new factorization, not repeat the whole generic classification setup. |

### Chapter 4 — Linear Regression

| Location and source | What is introduced or restated | Recommendation |
| --- | --- | --- |
| §4.1, p. 37, [lines 12–47](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/04-linear-regression.tex#L12) | Fixed height/weight observations, arithmetic means, a population height variable for comparison | **Keep the local notation and the absence of sampling assumptions.** This finite-data optimization is not another probabilistic learning setup. The sample-mean definition can be compact, but the sample/population distinction is useful. |
| §4.3, pp. 39–40, [lines 183–202](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/04-linear-regression.tex#L183) | Means fixed by the data; one coefficient varied while the other is optimized | **Keep.** “Fixed” here describes optimization, not a fresh random-variable setup. |
| §4.6, pp. 42–43, [lines 395–444](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/04-linear-regression.tex#L395) | Scalar coordinates, vector inputs, observed/predicted outputs, design matrix, and shapes | **Keep the matrix construction and the `X`-is-a-design-matrix warning.** Compress only the already familiar generic input/output descriptions. Do not infer that every uppercase matrix is a random variable. |
| §4.7, p. 43, [lines 467–470](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/04-linear-regression.tex#L467) | Observed matrix and responses held fixed while coefficients vary | **Keep.** This short sentence is a good model for the proposed style. |
| §4.8, pp. 44–46, [lines 542–621, 678–707](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/04-linear-regression.tex#L542) | Concrete dataset, candidate coefficients, predicted versus observed response vectors, new input without its label | **Keep the worked example.** It demonstrates the abstract shapes and the fitting/prediction distinction. Optional wording compression should retain the calculations and the fact that the candidate is not claimed to be a fitted optimum. |
| §4.9, p. 46, [lines 712–754](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/04-linear-regression.tex#L712) | Input/output graph versus the prediction subspace of sample responses | **Keep.** These are genuinely different spaces, not redundant probability setups. |

### Chapter 5 — Linear Classification and the Perceptron

| Location and source | What is introduced or restated | Recommendation |
| --- | --- | --- |
| §§5.1–5.3, pp. 47–51, [lines 21–40, 235–286](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/05-linear-classification.tex#L21) | A fixed hyperplane and normal; later a real-valued score and encoded class labels | **Keep the geometry and label encoding.** These are deterministic objects; no population law or fresh explanation of uppercase notation is needed. |
| §5.4, pp. 51–52, [lines 415–446](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/05-linear-classification.tex#L415) | Binary sample, strict linear separability, prediction by a signed score | **Keep.** The new assumption is separability of the finite sample, not i.i.d. generation. |
| §5.5, p. 52, [lines 450–486](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/05-linear-classification.tex#L450) | Augmented coordinates and weights; a fixed extra coordinate | **Keep.** This representation change is exactly where an explicit local explanation is valuable. |
| §5.6, pp. 53–54, [lines 586–640](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/05-linear-classification.tex#L586) | Reuses binary labels and augmented inputs; evolves weights on a fixed sample | **Keep the correctness and boundary conventions.** Only the label reminder could become shorter; the algorithm does not need a probability-space setup. |
| §5.8, pp. 55–56, [lines 778–794](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/05-linear-classification.tex#L778) | Finite separable sample again; unit separating normal and rescaled inputs | **Keep the hypotheses and scaling change.** A brief reference can replace the repeated sample declaration, but normalization cannot be hidden. The convergence argument is deterministic. |

### Chapter 6 — k-Nearest Neighbors

| Location and source | What is introduced or restated | Recommendation |
| --- | --- | --- |
| §6.1, pp. 57–58, [lines 59–89](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/06-nearest-neighbors.tex#L59) | Indexed observations, finite labels, distance, neighbor indices, ties | **Keep.** These define an algorithm on observed data; no i.i.d. assumption is needed merely to run it. Its treatment of repeated observations is a model for the common sample convention. |
| §6.3.1, p. 59, [lines 160–179](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/06-nearest-neighbors.tex#L160) | I.i.d. training/test pairs, fixed support point, continuity, input-only neighbor selection, random nearest distance | **Keep in full.** This is the transition from an algorithm to a statistical guarantee; all the local conditions matter. |
| §§6.3.2, 6.4.1, pp. 59–60, [lines 182–209, 259–275](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/06-nearest-neighbors.tex#L182) | Conditional label probability named `p` at a fixed point, later the function `eta(x)`; two independent labels | **Keep the conditional-label experiment.** Introduce `eta(x)` once and use `p=eta(x)` locally if convenient, making clear these are not different probabilities. |
| §6.4.2, pp. 60–61, [lines 279–311](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/06-nearest-neighbors.tex#L279) | Uniform sample inputs, fixed subcube, indicator variables, random count | **Keep the new model and the count mechanism.** Preserve the statement that linearity of expectation does not itself need independence and that an expectation is not a guaranteed observed count. |
| §6.4.3, p. 61, [lines 343–350](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/06-nearest-neighbors.tex#L343) | Independence of coordinates under the uniform-cube law | **Keep.** Coordinate independence is different from independence of sample observations. |
| §6.5, p. 63, [lines 479–490](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/06-nearest-neighbors.tex#L479) | A different sampling distribution on a lower-dimensional surface | **Keep.** This changes the geometric probability model; it should not silently inherit the full-cube model. |

### Chapter 7 — Clustering and k-Means

| Location and source | What is introduced or restated | Recommendation |
| --- | --- | --- |
| §§7.1–7.2, pp. 64–65, [lines 6–14, 26–54, 74–80](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/07-clustering.tex#L6) | Unlabeled observations; a partition of their indices; centroids; generic vectors for a finite identity | **Keep.** The removal of labels is a framework change. The derivation is finite-data algebra, so an extra probabilistic setup would add clutter. |
| §§7.3–7.4, pp. 66–67, [lines 224–257](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/07-clustering.tex#L224) | Assignments versus centers, and which is fixed during each minimization; local reindexing of one cluster | **Keep.** These are optimization roles. “Independent of an index” in the summation proof is algebraic, not a claim of probabilistic independence. |

### Chapter 8 — Principal Component Analysis

| Location and source | What is introduced or restated | Recommendation |
| --- | --- | --- |
| §§8.1–8.3, pp. 69–71, [lines 15–21, 99–127, 136–155](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/08-pca.tex#L15) | A deterministic input and transformed vector; basis/eigenvector matrices | **Keep.** Here the lowercase output vector is a linear-algebra image, not a stochastic supervised label. Do not impose the generic learning roles on it. |
| §8.4, p. 71, [lines 197–225](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/08-pca.tex#L197) | Empirical moments and paired-coordinate observations, with a reference to population covariance | **Keep the empirical construction.** This already uses the right reference-and-application pattern. Consider bars or hats for empirical moments so that their symbols do not immediately become population parameters in §8.5. |
| §8.5, p. 72, [lines 239–256](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/08-pca.tex#L239) | Gaussian distribution parameters and density; explicitly no Gaussian assumption for PCA | **Keep the new model and that caveat.** Make the switch from empirical moments to distribution parameters clear without a new general RV tutorial. |

### Chapter 9 — Naive Bayes

| Location and source | What is introduced or restated | Recommendation |
| --- | --- | --- |
| §9.1, p. 73, [lines 13–26](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/09-naive-bayes.tex#L13) | Dataset, unknown joint law, i.i.d. observations, discrete outcomes, product probability of the sample | **Shorten the generic restart; keep the discrete restriction.** Use the indexed sample convention. The product is a probability for the ordered/indexed observation sequence; it is not needed to establish the subsequent empirical counting identities. Preserve the factorization with the general sampling-model discussion if relocating it. |
| §9.1, p. 73, [lines 27–51](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/09-naive-bayes.tex#L27) | Coin frequency again, then class, feature, and joint empirical counts | **Use one short reference to §2.7 and retain the three applied counting formulas.** The repeated heads example and repeated descriptions of indicators need not both be re-explained. |
| §9.1, p. 73, [lines 53–84](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/09-naive-bayes.tex#L53) | Population conditional probability again, followed by its exact empirical counterpart and count ratio | **Keep the empirical derivation and positive-count condition.** The fact that empirical frequencies form a probability law explains why the ratio is exact. The general population definition can be recalled in a clause. |
| §9.2, p. 74, [lines 89–128](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/09-naive-bayes.tex#L89) | Sparse exact matches; continuous inputs; Bayes reversal; class-frequency formula repeated | **Keep the statistical difficulty and why reversing a conditional alone does not fix it.** Reuse the class-frequency formula already displayed in §9.1 instead of displaying it again. Clearly scope the point-probability formulas to the discrete development. |
| §9.2, p. 74, [lines 131–159](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/09-naive-bayes.tex#L131) | Whole random feature vector and its coordinates; mutual independence conditional on a class; spam interpretation | **Keep in full, with consistent vector/index notation.** This is the defining new model assumption. Independence of features within a class is not sample independence or unconditional feature independence. |
| §9.2, p. 75, [lines 162–196](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/09-naive-bayes.tex#L162) | Bayes classifier again, factorized class likelihood, and log-score rule | **Keep the factorization and logarithmic form.** Shorten the generic Bayes-classifier recap and, if combining the nearby derivations, display the full reversal once. Do not omit the denominator/positivity explanation or the transition from true to estimated probabilities. |

### Local exercise setups — keep them self-contained

These are independent mathematical problems rather than repeated chapter
introductions. Their assumptions may deliberately differ from the main
learning model. Source instructions and external homework identifiers have
not been re-audited here, and no solutions are supplied.

| Exercise and PDF pages | Local objects or assumptions | Recommendation |
| --- | --- | --- |
| Problem formulation and sampling, pp. 4–5, [source](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L74) | Shared random `Z`, binary sample inputs and labels; a second construction with `Y_i=X_i` | Keep the explicitly different dependence structures. They must override, not inherit, a global i.i.d. assumption. |
| Constructing polynomial features, pp. 6–7, [source](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L205) | Four numerical coordinates and deterministic feature maps | Keep the local feature definition; a sampling law is unnecessary. |
| The cost of discarding information, p. 7, [source](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L230) | Raw random input `S`, positive masses, deterministic target, representation | Keep: this gives an actual finite probability model, not another generic input/label dictionary. |
| Expressiveness depends on the representation, p. 8, [source](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L322) | Four deterministic inputs, a target, candidate scores; uniform input probabilities only for the error question | Keep. The probability assumption belongs to the error calculation rather than the geometric impossibility claim. |
| Unseen labels and prior assumptions, pp. 8–9, [source](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L375) | Random target function, sampled training inputs, fresh input; averages over several kinds of randomness | Keep all of these roles. If revising, distinguish the i.i.d. input draws from the joint distribution after averaging over the shared random target. |
| Perfect training predictions by memorization, p. 10, [source](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L462) | Uniform finite input law, constant label, sample-dependent rule, distinct observed inputs | Keep, including the distinction between conditioning on the training sample and averaging over samples. |
| Selection makes a validation score optimistic, pp. 11–12, [source](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L606) | Coin-selection experiment; separate binary-label model, fixed candidate rules, random validation count | Keep the separate local model. It makes selection, rather than fitting, the source of dependence. |
| What an independent test set can certify, p. 13, [source](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L697) | Random selected predictor `H`, its random population risk, independent test observations | Keep. This deliberately differs from evaluating a specified fixed rule. |
| Added data and the deployment distribution, pp. 13–14, [source](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L754) | Class proportions change, within-class laws stay fixed, class-specific errors | Keep the changed distribution explicit. A reminder of the generic i.i.d. setup would not specify this problem. |
| Splitting records or splitting patients, p. 14, [source](https://github.com/ec1971/math-notes/blob/654059006789326b9d67eb83e05fb0d610e280c3/ai/chapters/01-supervised-learning.tex#L784) | Patient labels, related records, random split assignments, an independent new patient | Keep. The unit of independence and intended deployment population are the exercise's substance. |

## 4. Notation changes that would reduce the urge to re-explain

### An indexed sample, not a literal set

§1.1 and §9.1 write `D` as a set, while §3.5 and §6.1 use an indexed
sample. Repeated values must retain their multiplicities for empirical
frequencies, empirical risk, and nearest-neighbor votes. Prefer throughout
the general learning notation

```tex
D=((\mathbf x_i,y_i))_{i=1}^n.
```

The distinct-input **set** `S_D` in the memorization exercise should stay
a set: it has a different purpose. The event space of possible values is
also different from the list of observations. Clarifying this once
prevents several later explanations from having to repair the notation.

### Stable coin data and a clear parameter change

Use `D` for an observed sequence throughout the continuing coin example;
use `N_H` for the random heads count and `n_H` for its observed value.
Discuss the count likelihood under that name, retaining the binomial
factor and why it does not affect the maximizing parameter. Use `theta`
from the outset rather than introducing `p` immediately before it.

When introducing the Bayesian model, state that tosses are independent
**conditional on `Theta`**. A shared random parameter can make them
dependent after averaging over the prior. The discrete two-candidate-coin
example and the continuous Beta prior should remain visibly distinct.
This is a reason to retain an explicit local model change, not to compress
everything into “the same setup.”

### Separate sample indices from coordinate indices

`X_i` denotes the input of observation `i` in §§1.1 and 6.4, but denotes
coordinate `i` of a random vector in §2.5 and §9.2. The sine example in
§3.6 also uses subscripts for input coordinates. For the common supervised
notation, reserve `i` for observations and `j` for features. One possible
unambiguous convention is

```tex
X_i \quad\text{(the ith random input vector)},
\qquad
X^{(j)} \quad\text{(coordinate j of a generic input X)},
\qquad
x_{ij} \quad\text{(observed coordinate j in example i)}.
```

Alternatively, bold random vectors and use scalar subscripts for their
components. Choose one convention rather than changing all source notation
indiscriminately. Named local examples can retain familiar coordinate
notation when their scope is explicit.

The design matrix `X` in Chapter 4 is a legitimate conventional exception;
the existing one-line explanation should stay. Likewise, PCA currently
puts observation numbers in superscripts; this does not cause a
mathematical error, but adopting a coordinate convention elsewhere must
account for it. A limited notation cleanup is preferable to adding
warnings at every occurrence.

### Distinguish quantities that look similar

- `P` is a probability measure in the formal foundations; `mathcal P` is
  the supervised joint law. Explain their relation in §2.1 rather than
  introducing the law anew in §3.1.
- `R_P(h)` is a deterministic functional evaluated at a specified rule;
  `R_P(hat h)` can vary because the fitted rule varies with training data.
  Keep this explanation in §3.5 and use a short conditioning reminder in
  the evaluation proof.
- Empirical means and covariances in §8.4 should be distinguishable from
  the parameters of a Gaussian law in §8.5. Bars or hats would clarify
  this without another paragraph about observations versus random variables.
- `p=eta(x)` in §6.3 is the value of a conditional-probability function
  at one fixed input, not a new model unrelated to §6.4's `eta`.
- A class prior `P(Y=y)`, a parameter prior `p_Theta(theta)`, and a
  posterior over labels are different uses of probabilistic modeling.
  Name the object when the role first appears; do not repeat the general
  definition of probability to explain the difference.
- Uppercase need not always mean random: `X` can be a design matrix and
  `H` can be a fixed hyperplane. The local meanings of `H` as heads,
  a population height variable, or a random predictor should not be forced
  into one document-wide interpretation. Explain actual changes of role
  once where they occur.

## 5. Examples of the proposed prose

These are reviewable examples, not edits already applied to the notes.

**Opening of §3.1:**

> Retain the supervised pair $(X,Y)$ and joint law $\mathcal P$ of §1.1.
> For the decision-theoretic benchmark, treat $\mathcal P$ as known and
> compare measurable prediction rules by their expected loss. Learning
> from an unknown law is considered again in §3.5.

This retains the new premise. The general measure definitions and the
concrete realized-value example would be preserved at their primary homes,
rather than silently removed.

**Opening of §9.1:**

> Consider the indexed supervised sample $D$ of §1.1, with discrete
> features and labels. Applying the empirical distribution of §2.7 to
> class events, feature events, and their intersections gives …

The three existing counting formulas can follow immediately. The exact
empirical conditional-probability calculation remains fully spelled out.

**The transition in the conditional-risk example:**

> Keep the distribution fixed and now vary the two predictions
> $c_1=h(x_1)$ and $c_2=h(x_2)$.

This short sentence does the important work. The example's numerical
distribution and subsequent pointwise-risk calculations stay intact.

**Opening of the conditional-mean proof:**

> For a fixed input $x$, write $r_x(c)=\mathbb E[(Y-c)^2\mid X=x]$.
> Add and subtract $\mu_x$ inside the square.

The proposition already states the finite-moment hypothesis and defines
`mu_x`. The proof should still explain why the conditional cross term
vanishes and how pointwise minimization yields overall optimality.

**The evaluation proof's scope:**

> Conditional on the information used to fit and select the rule, hold
> that rule fixed. An independent test observation still has law
> $\mathcal P$, so its expected loss is the rule's population risk.

For a random selected predictor `H` independent of the test sample, the
corresponding identity is

```tex
\mathbb E[\widehat R_{\mathrm{te}}(H)\mid H]=R_{\mathcal P}(H).
```

The original sum-of-losses derivation is retained. This specifies the
relevant randomness more directly than another explanation of uppercase
and lowercase letters. Unbiasedness of a fixed-rule average uses the
appropriate marginal expectations; the independence assumptions also
support the sampling interpretation and convergence statement. Keep those
roles distinct rather than attributing every step to independence.

## 6. Suggested order of revision

1. **Agree on the conventions first:** indexed samples, coin-data versus
   count notation, and sample versus coordinate indices. These are small
   decisions that prevent later prose from needing repeated repairs.
2. **Consolidate the formal probability reference in §2.1:** incorporate
   the general joint/marginal definition and the two Bishop-notation
   explanations, preserving their distinct information and examples.
3. **Shorten only the clear repeated openings:** §3.1, the beginning of
   §9.1, and the repeated risk explanation before the §1.6 proof. Keep
   short local reminders and the actual new assumptions.
4. **Preserve the important detailed passages:** fixed versus fitted
   predictors, the two stages of the conditional-risk example,
   Bayesian conditional independence, the k-NN guarantee, and every
   self-contained exercise setup.
5. **Review local presentation last:** shorten repeated reminders within
   the conditional-mean proof, use `p=eta(x)` consistently, and distinguish
   empirical moments from Gaussian parameters. Leave the finite-data
   derivations of regression, perceptron convergence, and clustering
   without unnecessary probability assumptions.

There is no need to shorten every chapter or move all detail into remarks.
The aim is to place a complete explanation where it first does the work,
then let later explicit statements describe the argument's current scope.

## 7. Proposed editing instruction

If this policy is adopted, the following could be added to the AI editing
instructions; it has not been installed as a rule by this audit:

> Establish shared probability and sample notation at its primary
> introduction. At later uses, give a short reminder and state new or
> changed assumptions explicitly, rather than reintroducing the full
> input/output dictionary. Preserve detailed explanations of what is
> random, observed, conditioned on, held fixed, or optimized wherever
> those distinctions drive the argument. Keep theorem hypotheses and
> exercise models locally complete. Do not impose a global i.i.d.
> supervised setup on deterministic derivations, Bayesian mixtures,
> unsupervised methods, or deliberate counterexamples. Consolidating
> explanations must preserve their mathematical information and useful
> personal insights.
