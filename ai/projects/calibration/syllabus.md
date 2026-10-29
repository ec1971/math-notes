# Syllabus: understanding confidence calibration through one paper

For Jingchao Liu · prepared 29 October 2026.

This accompanies the [project selection and rationale](README.md).
**Default route:** Guo et al., *On Calibration of Modern Neural Networks*
(ICML 2017). Start at Session 1. The first milestone is an independently
defensible understanding of the paper and supplement. Implementation tests
that understanding; exact benchmark reproduction comes later.

Nothing here is marked completed. All proposed exercises below are
**independently formulated study supplements**, not numbered exercises
attributed to a textbook or paper. Attempt them before requesting solutions.
Derivation targets specify what to recover; they are not worked solutions
to be copied into permanent notes.

Navigation: [Resource index](#resource-index) ·
[Week 1](#week-1-connect-probability-and-classification-to-the-paper) ·
[Week 2](#week-2-train-and-inspect-one-small-neural-network) ·
[Week 3](#week-3-understand-what-calibration-measures) ·
[Week 4](#week-4-derive-and-implement-temperature-fitting) ·
[Week 5](#week-5-understand-the-remaining-paper-and-supplement) ·
[Week 6](#week-6-demonstrate-independent-understanding) ·
[Optional reproduction/extension](#optional-weeks-78-reproduction-and-one-extension) ·
[Double descent](#alternative-b-interpolation-and-double-descent) ·
[LLM self-assessment](#later-branch-language-model-self-assessment).

## Resource index

| Resource | Open | What it contains |
| --- | --- | --- |
| Project overview | [Overview and alternatives](README.md) | Project choice, fit with the current notes, and milestones. |
| Session 1 detailed reading pack | [Printable PDF](build/session-01.pdf) · [LaTeX source](session-01.tex) | Guided paper reading, Figure 1 worksheet, five diagnostic problems, optional reference notes with worked examples, handwriting space, and a session record. |
| Paper and prerequisite readings | [Sources to keep open](#sources-to-keep-open) | The primary paper, supplement, existing notes, targeted textbook/course readings, documentation, and reference implementation. |

The reading-pack PDF is generated locally. From the repository root, run
`make ai-session-01`, then open the PDF linked above. In VS Code, open
`ai/projects/calibration/session-01.tex`, run **LaTeX Workshop: Build LaTeX
project**, then **LaTeX Workshop: View LaTeX PDF file**. Print on A4 at
actual size, optionally double-sided. The pack identifies the assigned
article pages to keep beside it.

## How to use the schedule

Allow 2–3 hours per session. A useful 150-minute default is 15 minutes
of closed-book recall, 45 of targeted reading, a 10-minute break, 55 of
derivation or implementation, and 25 of explanation and recording the next
obstacle. On coding-heavy days, use the main reading block for debugging
or source inspection. On proof-heavy days, use it for a second derivation.
A session need not produce reading, proofs, code, and polished notes.

Use six sessions plus a rest/flex day per week. The 36-session core is
about 72–108 hours. Stretch the calendar as needed; the six-week arrangement
is a first estimate, and supplement work may require extra sessions.
Preserve both morning pure-mathematics blocks. These hours come from the
existing applied-AI time, without an additional Cornell completion quota.

Each session has a question, a reading target, an active task, and evidence
of understanding. If the exit task fails, isolate and repair the missing
step. If it is easy, advance without redundant reading. If a concept blocks
two sessions, insert one focused bridge with a worked example, then return
to the project. Do not turn every gap into an entire prerequisite course.

## Sources to keep open

Use one primary explanation per obstacle; this is a reference shelf.
Section numbers refer to the linked D2L edition, not Cornell lectures.
Use the published ICML paper and its separate supplement as the fixed
reading target, rather than mixing versions.

| Key | Source | Assigned use |
| --- | --- | --- |
| P | [Published paper, 10 PDF pages](https://proceedings.mlr.press/v70/guo17a/guo17a.pdf), [publication record](https://proceedings.mlr.press/v70/guo17a.html) | Begin on Day 1. Read Sections 1–6, figures, tables, and related-work discussion. Bibliography entries are leads, not a requirement to master every cited paper. |
| S | [Supplement, 4 PDF pages](https://proceedings.mlr.press/v70/guo17a/guo17a-supp.pdf) | S1: interpreting the calibration estimate; S2: entropy/constrained optimization; S3: additional metrics and results. |
| L | [Existing AI concept map](../../README.md), especially [probability](../../chapters/02-probability-and-inference.tex), [decision theory](../../chapters/03-decision-theory.tex), [evaluation](../../chapters/01-supervised-learning.tex), [linear classifiers](../../chapters/05-linear-classification.tex) | Recall and targeted repair. Use the analysis notes on differentiation and the chain rule for calculus questions. |
| D1 | D2L [§4.1, Softmax Regression](https://d2l.ai/chapter_linear-classification/softmax-regression.html) | Scores, probabilities, likelihood, cross-entropy. |
| D2 | D2L [§5.1, Multilayer Perceptrons](https://d2l.ai/chapter_multilayer-perceptrons/mlp.html), [§5.3, Forward/Backward Propagation](https://d2l.ai/chapter_multilayer-perceptrons/backprop.html) | One hidden layer, computational graphs, chain rule. Read the mathematics without adopting the book's software framework. |
| D3 | D2L [§3.7, Weight Decay](https://d2l.ai/chapter_linear-regression/weight-decay.html), [§7.2, Convolutions](https://d2l.ai/chapter_convolutional-neural-networks/conv-layer.html), [§8.5, Batch Normalization](https://d2l.ai/chapter_convolutional-modern/batch-norm.html) | Operations and relevant training hypotheses for the architecture comparisons. |
| O | Boyd and Vandenberghe, [*Convex Optimization*, freely available book](https://stanford.edu/~boyd/cvxbook/) | Only §3.1.3–3.1.5 for first/second-order convexity conditions and examples; the opening of §5.1 for the Lagrangian; §5.5.3 for the relevant optimality conditions. Use as a reference for Sessions 20 and 27–28, not a cover-to-cover assignment. |
| F | Cornell CS 4780 [logistic regression](https://www.cs.cornell.edu/courses/cs4780/2018fa/lectures/lecturenote06.html), [gradient descent](https://www.cs.cornell.edu/courses/cs4780/2018fa/lectures/lecturenote07.html), [neural networks](https://www.cs.cornell.edu/courses/cs4780/2018fa/lectures/lecturenote20.html) | Alternative explanations for Weeks 1–2, selected only when D1/D2 leave a specific gap. This keeps the project connected to the existing course without creating duplicate assignments. |
| T | [Official PyTorch Quickstart](https://docs.pytorch.org/tutorials/beginner/basics/quickstart_tutorial.html), [CrossEntropyLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html), [FashionMNIST loader](https://docs.pytorch.org/vision/stable/generated/torchvision.datasets.FashionMNIST.html) | Training/evaluation workflow, loss interface, data access. Match documentation to the installed version when coding. |
| C | [Authors' temperature-scaling code](https://github.com/gpleiss/temperature_scaling) | Compare after your own implementation. Explicitly unmaintained; restoring the historical PyTorch environment is unnecessary. |

## Prerequisite map and diagnostic

The notes show that explanations are present, not that they can already
be independently recalled. Use the map to decide where to slow down.

| Capability | Evidence in the notes | Sprint treatment |
| --- | --- | --- |
| Conditional probability/expectation, empirical averages | Developed in probability | Test with a finite table; repair locally in Week 1. |
| MLE, loss, risk, sampling, splits | Developed in Chapters 1–3 | Reconstruct likelihood and name the randomness. |
| Affine maps and linear classification | Regression/perceptron chapters | Reuse geometry; add probability outputs. |
| Derivatives of compositions | Analysis differentiation/chain-rule chapters | Apply to softmax/networks; check matrix dimensions explicitly. |
| Gradient descent and numerical stability | Independent capability not established | Learn in Weeks 1–2; compare manual updates with autograd. |
| Neural-network training/evaluation | Independent capability not established | Train a small model in Week 2. |
| Calibration, proper scoring, uncertainty analysis | New focused material | Develop in Weeks 3–4 without presuming a completed statistics course. |
| Constrained entropy maximization | New focused material | Week 5 bridge; allow extra time for boundary cases. |

Measure-theoretic probability, advanced topology, completed PCA, Bayesian
neural networks, Transformers, RL, and large-scale training are unnecessary
for the first implementation. Architecture vocabulary is needed to read
the full paper; training each named architecture is unnecessary for
understanding its role in a comparison.

## What counts as understanding the whole paper

Keep a short audit with one row per section, numbered equation, figure,
and table in P and S. Record its question, symbols/axes, assumptions,
reasoning or comparison, and unresolved issues. This is a working aid,
not a polished paragraph for every object.

By the end, be able to:

- State the research question and distinguish accuracy, calibration,
  probability quality, and usefulness.
- Explain every mathematical object; reconstruct essential derivations
  and the supplement's argument, identifying approximations and conditions.
- Explain every calibration method's inputs, fitted quantities, objective
  or statistical rule, and prediction-time operation. Implementing all
  comparison methods is unnecessary; understanding them is required.
- Interpret each figure/table: unit of observation, varied factor, metric,
  comparison, permissible inference, and missing information.
- Recognize architecture operations sufficiently to interpret the
  experiments. An unexplained model-family name remains an open gap.
- Explain related uncertainty methods and the scope of the paper's claims.
  Reproving every result in the bibliography is unnecessary.
- Rebuild the central computation from a blank file and defend the argument
  without reading the paper. A running script alone does not establish
  comprehension.

Distinguish **central method understood**, **whole selected paper
understood**, and **specified experiment reproduced**. Completing the first
does not establish the second or third.

## Week 1: connect probability and classification to the paper

**Purpose:** see the research question immediately, then construct the
probabilistic classifier from concepts already in the notes.

### Session 1 — first reading and diagnostic

Use the **[Session 1 detailed reading pack](build/session-01.pdf)**
([LaTeX source](session-01.tex)) for the guided reading, Figure 1 worksheet,
diagnostic, optional reference notes, and handwriting space.
See the [resource index](#resource-index) for build and preview instructions.

Read P's abstract, introduction, and Figure 1. Write five sentences:
problem, why accuracy might miss it, proposed kind of remedy, useful
evidence, and unfamiliar terms. Make a glossary without following every
reference.

Then attempt these closed-book tasks: compute a conditional probability
from a finite joint table; write a binary-label likelihood; distinguish
population risk from empirical loss; explain why fitting on test labels
changes the interpretation of a test score; differentiate squared loss
for an affine predictor and name the dimensions.

**Evidence:** one page with the question, attempted answers, and two urgent
gaps. Unfinished answers determine where to slow down, not whether to begin.

### Session 2 — scores are not probabilities

Use L's classifier geometry and D1's probabilistic setup. Start with
z = wᵀx + b. Contrast its sign with a probability. Derive the sigmoid from
log[p/(1−p)] = z; find its range, monotonicity, derivative, and limits.

**Task:** hold predicted labels fixed while changing score magnitudes.
Construct a tiny example with identical classifications and different log
losses. Explain why perceptron updates differ from logistic-likelihood
gradients.

**Evidence:** derive the sigmoid from log odds and explain the additional
claim made by a probability output.

### Session 3 — likelihood gives the objective

Revisit L's MLE discussion and D1's loss. Derive binary negative log
likelihood and its gradients with respect to z, w, and b. Separate the
independence used in a likelihood factorization from correct specification
of the conditional probability model.

**Task:** express the loss as log(1+exp(z))−yz and investigate stable
evaluation for large |z|. Compute one update by hand. Check a few
coordinates using central finite differences at several step sizes.

**Evidence:** explain the residual-like gradient factor and why excessively
small finite-difference steps can be inaccurate.

### Session 4 — multiclass softmax and stability

Read D1's softmax/cross-entropy discussion. Use X ∈ R^(B×d),
W ∈ R^(d×K), b ∈ R^K, and batch logits Z = XW+b. Derive row-wise
softmax, invariance under adding a common scalar to one row, and stable
log-sum-exp.

**Task:** derive ∂ℓ/∂z_k = p_k−1{k=y}, then the gradients for the mean
batch loss. Check shapes and the averaging factor. Compare a three-class
hand example and large-magnitude logits with the PyTorch loss interface.

**Evidence:** explain why that interface expects logits in this setup,
and why applying softmax before the loss changes the computation.

### Session 5 — a complete small optimization loop

Use T for tensors, gradient accumulation, and optimizer mechanics.
Generate a two-dimensional classification dataset with an explicit
sampling rule. Fit a linear logistic/softmax model; a manual full-batch
gradient loop is sufficient before using an optimizer.

**Task:** compare analytic gradients, finite differences, and autograd
on one tiny batch. Compare loss curves with one reasonable and one
excessive learning rate. Distinguish optimization failure from poor
generalization.

**Evidence:** reproduce an update, including its sign and scale, and
identify a plausible explanation for a nonfinite loss.

### Session 6 — reconstruct, then return to the paper

Without looking, recover scores → probabilities → likelihood → loss →
gradient → update. Read P's definitions for orientation. Introduce
confidence C = max_k p_k(X), label Ŷ, and correctness A = 1{Ŷ=Y}.

**Task:** make a ten-prediction table with confidence and correctness.
Compare mean confidence with accuracy. Construct a second table showing
why equality of global averages does not imply calibration at different
confidence levels.

**Week 1 gate:** distinguish a score, probability vector, and correctness
indicator; train a tiny probabilistic classifier. Repair only the failed
link if the gate is not yet met.

## Week 2: train and inspect one small neural network

**Purpose:** learn the missing deep-learning mechanism and freeze an
evaluation protocol before studying calibration.

### Session 7 — a hidden layer as a composition

Read D2's MLP construction. Write H = ReLU(XW₁+b₁), Z = HW₂+b₂.
Identify dimensions, parameter counts, representations, and output
probabilities.

**Task:** show that affine layers without intervening nonlinearity collapse
to another affine map. Work through a small forward pass, identify active
ReLU coordinates, and discuss the derivative away from zero and the
implementation convention at zero.

**Evidence:** explain what the hidden layer adds without appealing to a
universal-approximation theorem.

### Session 8 — backpropagation is the chain rule

Read D2's computational-graph discussion. Starting from the softmax-loss
gradient, derive gradients through the second affine map, ReLU, and first
affine map. Keep the mean-loss factor consistent.

**Task:** compare a manual backward pass with autograd on a small batch.
Use finite differences away from ReLU kinks. Explain accumulation and
why gradients are cleared between ordinary updates.

**Evidence:** a shape-correct hidden-layer gradient and an explanation
of why reverse differentiation reuses intermediate quantities.

### Session 9 — design the data flow

Use T's FashionMNIST loader. Split its official training pool into 50,000
training, 5,000 model-selection, and 5,000 calibration examples. Reserve
the official test pool for final evaluation. Save indices and split seed;
inspect class counts.

**Task:** check disjointness. Any estimated preprocessing parameters use
training examples alone. Assign each decision to its permitted subset:
weights, checkpoint, temperature, and final report. Use generated data
temporarily if downloading is blocked and record that scope change.

**Evidence:** an unambiguous data-flow table and a concrete leakage example.
Four-way separation is a conservative study design, not a claim about the
paper's exact split protocol.

### Session 10 — train the first image classifiers

Follow T's training mechanics. Train a linear softmax baseline, then an
MLP 784 → 64 → 10 with ReLU. Proposed pilot settings: SGD, learning rate
0.1, batch size 128, at most 10 epochs, no augmentation or weight decay.
These are starting choices, not optimal settings or original-paper values.

**Task:** first verify that the model can overfit a tiny training subset.
Log loss/accuracy, inspect labels/shapes/gradients, and choose the checkpoint
by model-selection NLL. Leave calibration and test data out of that choice.

**Evidence:** a saved checkpoint, exact settings, runtime, and interpretable
loss curve. There is no required accuracy. Reduce training size if needed.

### Session 11 — evaluate and freeze logits

Inspect T's distinction between training/evaluation mode and disabling
gradient recording. Freeze the chosen model. Save logits, labels, and
identifiers for model-selection and calibration data. Do not inspect final
test metrics yet.

**Task:** reconstruct probabilities and mean NLL from saved logits.
Compare batched and individual predictions within numerical tolerance.
Keep preprocessing identical.

**Evidence:** predictions that can be analyzed without retraining, and a
clear explanation of what remains fixed when fitting a calibrator.
Explain why evaluation mode may make no numerical difference for this
particular MLP while still being correct practice.

### Session 12 — regularization and an empirical checkpoint

Read D3's weight-decay discussion selectively. Add an L2 penalty to the
objective and derive its gradient. Relate it to parameter norms; distinguish
that objective from optimizer-specific decoupled weight decay.

**Task:** explain the pilot's training/selection loss and accuracy. Repair
suspected bugs before launching more runs. A second regularization run
is optional.

**Week 2 gate:** explain forward pass, backward pass, training, and
evaluation; produce one trustworthy frozen model. An unexplained notebook
output does not meet this gate.

## Week 3: understand what calibration measures

**Purpose:** state the statistical target precisely and discover what
finite-sample metrics can hide.

### Session 13 — the population condition

Read P's definitions with L's conditional-expectation material. Express
top-label calibration as E[A | C] = C almost surely. With continuous C,
use a conditional-expectation function rather than dividing by a
zero-probability event C=c.

**Task:** construct a finite calibrated distribution and a distribution
where only global average confidence and accuracy agree. Explain why
calibration concerns predictions under a specified joint data law rather
than certifying an individual forecast.

**Evidence:** compute both sides of the finite example and identify what
changes under distribution shift.

### Session 14 — diagrams and finite samples

Return to P's Figure 1 and metric definitions. Implement reliability
diagrams with fixed confidence bins, mean accuracy, mean confidence, and
counts. Include endpoints consistently. Omit empty-bin conditional means
instead of assigning fictitious accuracy zero.

**Task:** check a ten-row table by hand. Simulate a known calibrated
forecast mechanism and see why its sampled diagram need not be diagonal.

**Evidence:** distinguish confidence histograms from reliability diagrams,
and explain uncertainty in a sparsely occupied high-confidence bin.

### Session 15 — ECE estimates a coarsened quantity

Read S1 with the metric discussion. Derive the weighted bin-gap statistic.
Separate the population target, the bin-level analogue, and the empirical
estimate.

**Task:** construct overconfidence and underconfidence that cancel within
a bin; separate them with finer bins. Then hold bins fixed and increase
sample size in simulation.

**Evidence:** explain resolution versus sampling noise and why fixed-bin
convergence does not reveal arbitrarily fine calibration structure.
Do not infer an unconditional convergence theorem from S1's approximation
without checking regularity and bin-refinement assumptions.

### Session 16 — proper losses and useful predictions

Use L's expected-loss reasoning and D1's likelihood. For binary true
probability η and forecast q, minimize expected log loss by differentiation.
Handle η=0 or 1 through limits. Repeat for squared probability error,
the binary Brier loss.

**Task:** construct a calibrated constant forecast with little
discrimination. Explain why calibration alone does not identify P(Y|X).
Contrast NLL's use of a full probability vector with top-label confidence.

**Evidence:** derive expected Brier excess (q−η)² and explain the
difference between forecast quality and calibration estimation.

### Session 17 — multiclass distinctions

Define top-label calibration, classwise calibration
E[1{Y=k} | p_k] = p_k, and vector calibration
E[1{Y=k} | p] = p_k. Keep conditioning variables explicit.

**Task:** investigate a three-class example where controlling the top-label
confidence leaves other probabilities unconstrained. Compute multiclass
Brier loss by summing across classes and averaging over examples; record
that convention. Inspect high/low-confidence calibration-set mistakes
without changing the frozen model.

**Evidence:** explain why one scalar metric cannot certify every class,
subgroup, or deployment distribution. Keep unfinished counterexamples
explicitly unresolved.

### Session 18 — sampling uncertainty

For independent observations with a common correctness probability,
derive the variance of the empirical accuracy. Use simulation to relate
sampling variability to calibration gaps. Learn paired bootstrap
resampling: draw example indices with replacement and recompute a statistic.

**Task:** explain why before/after comparisons on the same examples need
the same resampled indices. Distinguish uncertainty conditional on a
frozen model from variability due to retraining. Recognize grouped or
correlated records as a different sampling problem.

**Week 3 gate:** analyze a new prediction table, name each metric's target,
and refute “low ECE implies a useful classifier.” A finite evaluation
does not certify exact population calibration.

## Week 4: derive and implement temperature fitting

**Purpose:** understand the transformation as a statistical model,
including its invariants, objective, and optimization conditions.

### Session 19 — one parameter and its invariants

Read P's temperature treatment. Define
q_k(T;z) = exp(z_k/T) / Σ_j exp(z_j/T), for T>0.

**Task:** prove preservation of the argmax set and specify tie-breaking.
Find T→0⁺ and T→∞ limits, including tied largest logits. Plot several
three-class probability vectors as T varies. Distinguish class ranking
within an example from confidence ranking across examples.

**Evidence:** explain unchanged top-1 accuracy for finite positive T in
exact arithmetic, and why not every ranking metric is preserved.

### Session 20 — the objective and its geometry

For frozen calibration logits z_i and labels y_i, set β=1/T:

~~~text
L(β) = (1/n) Σ_i [log Σ_k exp(β z_ik) − β z_i,y_i].
~~~

**Task:** derive L′ and show L″ is the average variance of z_ik under
q_i(β). Explain convexity in β and conditions for strictness. Investigate
an all-correct separable example and an example whose best nonnegative
inverse temperature is β=0.

**Evidence:** a correct claim about the parameter domain and boundary
optima. Convexity in β does not imply convexity in log T; a finite
positive minimizer need not exist.

### Session 21 — fit and independently check

Implement stable NLL and optimize s=log T, with T=exp(s), starting at
s=0. Check against a one-dimensional grid and the analytic derivative
in β. Record optimizer settings, any search bounds, stopping status,
and gradient/residual checks.

**Task:** verify that T=1 recovers original probabilities and rows sum
to one. Investigate grid/optimizer disagreement. Flag a solution heading
toward a boundary rather than silently clipping it.

**Evidence:** an inspectable fitting function with meaningful numerical
checks. The goal is trustworthy computation, not a software package.

### Session 22 — evaluate the prespecified comparison

Before inspecting test results, specify uncalibrated versus scaled
accuracy, mean NLL, Brier loss, ECE, histograms, and reliability diagrams.
Use 15 equal-width bins as primary ECE; specify 5 and 30 as diagnostic
sensitivity checks. Then evaluate the frozen model/calibrator on reserved
test data. Do not use those results to select a new model or temperature.

**Task:** check predicted-label invariance, including numerical near-ties.
Compare fitting-data and held-out changes.

**Evidence:** a before/after table and an interpretation whether the
change helps, harms, or is unresolved. Explain why fitting NLL does not
guarantee better test NLL or ECE. Initially good calibration is a valid result.

### Session 23 — comparison methods

Read P's binary/multiclass method descriptions. Implement binary histogram
calibration on generated data. Explain Platt, isotonic, and Bayesian
binning through fitted objects and prediction rules; compare vector and
matrix transformations with a scalar temperature.

**Task:** derive a bin's squared-loss optimum; solve a tiny isotonic
example by pooling adjacent violating blocks. Use L's Bayesian inference
to explain averaging over alternative binning models. Track which
transformations can change labels.

**Evidence:** a method card for every comparator: inputs, objective/rule,
fit data, flexibility/parameter count, prediction operation, overfitting
risk. Consult an original reference for a specific opaque step rather
than equating a method name with understanding.

### Session 24 — explain from a blank page

Give a 15-minute account: problem → probabilities → measurement →
transformation → fit → evaluation → limitations. Recover the temperature
objective and invariance proof without code.

**Task:** compare with C after reconstruction. Explain differences in
data handling, numerical choices, and device assumptions. List paper
sections that remain unclear.

**Week 4 gate:** central method understood and a small demonstration
evaluated. The full-paper and supplement milestone remains open.

## Week 5: understand the remaining paper and supplement

**Purpose:** close gaps in architecture, empirical arguments, comparison
methods, and constrained optimization.

### Session 25 — architecture operations

Use D3 for convolution, normalization, and regularization. Work a small
convolution/pooling example. Draw residual addition and dense
concatenation; distinguish dimensions, parameter sharing, and information
flow. Write batch normalization's batch statistics, learned scale/shift,
and evaluation-time operation.

**Task:** make mechanism cards for the architecture families named in P.
For text models, explain embedding averaging and the role of gates/state
in a tree-structured recurrent network. Follow the relevant P reference
for any operation that remains unexplained.

**Evidence:** trace data through the operations and explain why an
architecture change is more than a vague change in “capacity.” Insert
an extra session if recurrent models are entirely new.

### Session 26 — empirical explanation versus evidence

Read P's training/architecture comparisons and captions. Identify
observed patterns, proposed mechanisms, and causal claims separately.
Determine what changed and what was held fixed; flag absent details.

**Task:** calculate how increasing logit magnitude changes NLL for one
correctly and one incorrectly classified point. Explain how accuracy
and probability loss can move differently without contradicting
expected-loss minimization.

**Evidence:** a ledger labeling central statements as identities,
empirical observations, proposed explanations, or unresolved. Treat
historical explanations of normalization effects as claims to assess.

### Session 27 — entropy and constrained optimization

Use O selectively for the Lagrangian and optimality conditions. For S2,
define finite-distribution entropy. Derive its uniform maximizer
under normalization, then add one affine moment constraint and a
Lagrange multiplier. Work a two-outcome example first.

**Task:** derive the interior stationary exponential-family form.
Use concavity to distinguish stationarity, global optimality, and
uniqueness. Check feasibility, boundary points, and whether uniqueness
of probabilities implies uniqueness of multipliers.

**Evidence:** explain why setting derivatives to zero alone is an
incomplete proof. A full optimization course is unnecessary; these
conditions still matter.

### Session 28 — reconstruct and audit S2

Reconstruct S2's indexed entropy argument with one normalization per
observation and a shared moment constraint. Recompute derivatives rather
than trusting printed constants. Check finite-multiplier existence and
whether its sign supports positive, label-preserving temperature.

**Task:** connect the moment condition to L′(β)=0. At a finite interior
solution, derive the equality between mean entropy and mean NLL on
fitting data. Explain why this is not automatically a test-data identity
or a boundary-optimum statement.

**Evidence:** a correct conditional argument. Separate an
exponential-family characterization from a universal positive-temperature
claim. Construct a small counterexample when an unstated hypothesis fails;
record source issues explicitly.

### Session 29 — finish the metrics/results audit

Revisit S1 and S3. Identify each reported metric, scale, and interpretation.
Compare conclusions across metrics. Finish method cards, including the
extension of binary procedures to multiclass probabilities and the
effect of renormalization.

**Task:** explain one favorable, one unfavorable, and one ambiguous method
comparison. Identify absent variability estimates, calibration sample-size
questions, and details needed for reproduction.

**Evidence:** no unexplained numerical column or calibration method.
Separate unavailable implementation details from conceptual gaps.

### Session 30 — related work and scope

Read P's related-work discussion and conclusion. Distinguish a distribution
over weights, a predictive distribution, top-label confidence, and a
recalibration map. Relate this to L's Bayesian inference/uncertainty.

**Task:** state three supported conclusions and three tempting claims
requiring more evidence. Address distribution shift, subgroup reliability,
individual correctness, and the difference between forecasting and
“knowing that one knows.”

**Week 5 gate:** every section has been read and audited, with major
arguments and comparisons reconstructible. Schedule specific repairs
before the final defense if the supplement or a comparator remains opaque.

## Week 6: demonstrate independent understanding

**Purpose:** turn familiarity into evidence of recall, reconstruction,
and scientific judgment.

### Session 31 — critique your own experiment

Without changing the fitted system, compute paired bootstrap intervals
for test-metric differences. Use the same resampled indices for both
methods and recompute the statistic according to its fixed bin rule.
Record a bootstrap seed and, for example, 1,000 resamples.

**Task:** explain why this analysis conditions on the trained model and
fitted calibrator, omitting their variability. Inspect prespecified bin
sensitivity without searching for a favorable headline score. Discuss
bootstrap limitations for a nonsmooth binned statistic.

**Evidence:** interpretation matching the uncertainty estimate's scope.
Another training seed is optional here, not necessary to read the paper.

### Session 32 — reconstruct the mathematics

Close the sources. Recover the likelihood/softmax gradient, population
calibration condition, bin statistic, temperature invariance, inverse-
temperature derivatives, and constrained entropy argument.

**Task:** check each against a hand example before comparing with sources.
Identify exactly where independence, positivity, interiority, and
same-distribution assumptions enter.

**Evidence:** no unexplained central equality. Repair a failed step
rather than rewriting the entire chapter.

### Session 33 — rebuild the central computation

From a blank file and saved calibration logits/labels, recreate stable
NLL, positive-temperature fitting, and prediction transformations.
Compare against the earlier implementation.

**Task:** include T=1, extreme logits, tied maxima, nearly uniform outputs,
and a fit drifting toward a boundary. Explain failure handling and
finite search bounds.

**Evidence:** code corresponding directly to the derivation, without
unnecessary packaging or production abstractions.

### Session 34 — present figures and competing explanations

Present every P/S figure and table aloud: question, axes/columns,
comparison, inference, limitation. Explain how another experiment could
test a competing explanation.

**Task:** list what faithful reproduction requires. Mark details as
available, missing, or version-sensitive. Separate reported paper
evidence from your small demonstration.

**Evidence:** central results have an explanation beyond “the authors
say so.” Unreproduced results remain reported results.

### Session 35 — oral defense

Give a 25–30-minute explanation without reading a script. Answer the
oral questions below. Ask a reader or assistant to challenge the argument,
withhold solutions during the attempt, and identify gaps.

**Task:** explain a method failure case, a measurement failure case, and
an experiment discriminating two explanations. Repair actual gaps;
there is no numerical pass percentage.

**Evidence:** another reader could reconstruct the method and understand
why its evidence falls short of a universal guarantee.

### Session 36 — close the milestone and choose a next question

Prepare a short report: question/setup, mechanism/derivations, paper
evidence, your demonstration, limitations/open issues, next experiment.
Link existing code/artifacts. Roughly 4–6 pages is a useful estimate,
not a length requirement.

**Task:** complete the full-paper audit. Mark understanding complete only
when central comprehension gaps are resolved. A flaw in a source can be
understood and documented without endorsing it; an unexplained step in
your own reasoning remains open. Use \todo{...} for unresolved mathematics
in permanent LaTeX notes.

**Week 6 gate:** choose reproduction, an extension, or another direction.
Stopping with one deeply understood paper is a successful outcome;
publication is optional.

## Oral questions for the first milestone

These are independent study supplements. Answers should include examples
or derivations when a slogan would conceal the mechanism.

1. What is calibrated, under which distribution, and conditional on what?
2. Can identical accuracy coexist with different NLL? Can mean confidence
   equal accuracy while calibration fails?
3. Can calibration coexist with uninformative predictions?
4. How does a probability model give the softmax-loss gradient?
5. What do reliability diagrams estimate, and what can binning hide?
6. How do top-label, classwise, and vector calibration differ?
7. What minimizes expected log loss in the ideal unrestricted problem?
   Why need finite training not attain that ideal?
8. Why does positive temperature preserve labels? What happens at ties
   and limiting temperatures?
9. Which temperature parameterization gives a convex objective? When
   can its optimum fail to be finite and positive?
10. Why does fitting-data improvement fail to guarantee held-out
    improvement or subgroup reliability?
11. How do comparator methods differ in flexibility and label changes?
12. What does the entropy argument establish under its hypotheses?
    Which sign, feasibility, and interiority conditions require checking?
13. Which central statements are identities, observations, or proposed
    explanations? What would justify a causal interpretation?
14. What changes under deployment shift?
15. What did your experiment establish, what remains reported by the
    paper, and what would a faithful reproduction require?
16. Why does calibrated forecasting alone not demonstrate metacognition,
    subjective experience, or a human-like confidence mechanism?

## Minimal experiment record and resource boundaries

Start in a separate experiments repository when implementation begins,
not merely to hold a plan. A training script, calibration/analysis script
or notebook, short README, and saved settings/results suffice.

Record the question; model/shapes; data source/version; split indices
and seed; preprocessing; checkpoint rule; loss/optimizer/settings; training
seeds; device/package versions; runtime; temperature fitting/bounds;
metric and bin conventions; before/after figures; uncertainty scope;
deviations; and interpretation. Save raw logits where useful.

Assume a CPU and small models. No CUDA, particular Apple accelerator,
paid API, or cloud budget is required. If slow, profile a short run,
reduce scope, and document it. Synthetic data can establish a mechanism
but does not substitute for evidence about a trained model.

Do not force an expected result: good initial calibration, T near one,
worse test ECE, boundary-seeking fits, and unresolved changes are possible.
Debug errors; preserve genuine negative findings. After inspecting final
test results, further development is exploratory until independently
evaluated on fresh held-out data.

## Optional Weeks 7–8: reproduction and one extension

These follow understanding. Use six sessions per week as an estimate;
extend if the original setup requires more work.

### Week 7 — specify and attempt a reproduction

**Session 37:** choose one exact figure comparison or table row. Record
original data, model, training, splits, calibration, metric, and artifacts.
Identify missing details before running.

**Session 38:** inspect released model/data/code provenance. Verify
architecture, preprocessing, label order, and whether calibration examples
were used in model training/selection. An arbitrary pretrained model
does not reproduce a named row.

**Session 39:** choose the feasible claim. Re-evaluating an exact checkpoint
is narrower than retraining. Changing architecture/data is an adaptation.
If artifacts/compute are unavailable, state that and retain a useful
adapted experiment without relabeling it faithful reproduction.

**Session 40:** run the baseline; independently check metric computation
on a tiny sample. Keep original conventions distinct from any improved
evaluation protocol.

**Session 41:** calibrate and compare discrepancies. Inspect preprocessing,
splits, checkpoints, optimization, and metric definitions before proposing
a new scientific explanation.

**Session 42:** report agreements, discrepancies, unavailable evidence,
and strength of the claim. Add training seeds when retraining is feasible.
Do not close the reproduction milestone on an adapted demonstration.

### Week 8 — default extension: calibration sample size

**Question:** how does fitting uncertainty depend on calibration sample
size, conditional on one trained classifier? Fix weights, preprocessing,
and the evaluation set; vary the calibration subset.

**Session 43:** prerecord sizes, for example 100, 500, 1,000, 5,000;
20 recorded subsampling seeds if feasible; primary outcomes of test NLL
difference and fitted temperature; identity-transformation baseline.
Using the already inspected test pool makes this exploratory rather
than new independent confirmation.

**Session 44:** implement subset sampling. Nested subsets within each seed
allow paired comparisons; explain dependence from reused examples.

**Session 45:** fit and inspect temperatures, including extremes and
boundary-seeking behavior. Do not remove unstable results to improve plots.

**Session 46:** plot parameter/evaluation-change distributions. Separate
calibration-subset variation, evaluation-sample uncertainty, and
retraining variation.

**Session 47:** inspect prespecified secondary metrics and bin sensitivity.
Explain why one classifier does not establish a universal sample-size law.

**Session 48:** write the extension report and select a next question.
An inconclusive finding is sufficient. Ideas generated after seeing
results are exploratory and need new evidence for confirmation.

A controlled synthetic distribution shift is an alternative extension,
not an additional simultaneous project. A corruption or changed label
mechanism must retain interpretable ground truth; arbitrary image
alterations need not preserve the original label.

## Alternative B: interpolation and double descent

Choose this **instead of** Route A if linear-model geometry is more
compelling. It directly extends least squares, but the target paper's
other model families and supporting information add prerequisites.

Target: Belkin, Hsu, Ma, and Mandal,
[*Reconciling modern machine-learning practice and the classical
bias–variance trade-off*](https://www.cs.columbia.edu/~djhsu/papers/biasvariance-pnas.pdf)
(PNAS 2019). Use the supporting-information link from the
[publication](https://doi.org/10.1073/pnas.1903070116) for the full protocol.

**Question:** what determines prediction error around interpolation, and
why does selection among interpolating solutions matter?

Use four six-session modules, around 48–72 hours, for the central linear/
random-feature project. Allow additional sessions for the paper's other
experiments and supporting material before declaring full-paper understanding.
Random-matrix asymptotic theorems are not first prerequisites.

Targeted bridges: Cornell's [bias–variance note](https://www.cs.cornell.edu/courses/cs4780/2018fa/lectures/lecturenote12.html)
for B1; Goodfellow, Bengio, and Courville's [*Deep Learning*, §§2.8–2.9](https://www.deeplearningbook.org/contents/linear_algebra.html)
for SVD and the pseudoinverse in B2; the [CS229 linear-algebra reference](https://cs229.stanford.edu/section/cs229-linalg.pdf),
§§3.6, 3.9, and 4.4, for rank, null spaces, and least squares as needed.
These replace broad prerequisite courses; work the small examples before
returning to the capacity sweep.

| Module | Six sessions in sequence | Evidence |
| --- | --- | --- |
| B1. Prediction and interpolation | Read question/figures; distinguish training/test risk; derive squared-loss bias–variance over training samples; solve an underdetermined system; characterize all solutions with its null space; construct interpolants with different predictions | Explain why parameter count and training error do not specify generalization. |
| B2. Minimum norm and numerical geometry | Learn thin SVD on a small example; construct pseudoinverse; derive minimum-norm selection; examine label perturbations along small singular values; compare stable solvers with normal-equation inversion; implement a frozen random-feature map | Derive Φᵀ(ΦΦᵀ)⁻¹y under full row rank while explaining why it is not the general preferred numerical algorithm. |
| B3. Controlled capacity sweep | Fix generating law and independent test pool; draw a maximum feature bank with nested prefixes; sweep count below/near/above sample size; log MSE/rank/norm/singular values; repeat recorded data/feature seeds; vary one noise or ridge setting | Plot uncertainty; distinguish an observed peak, its absence, and numerical artifacts. |
| B4. Paper audit and defense | Read all main sections; explain random versus trained features; learn enough neural-network/tree mechanisms for comparisons; inspect supporting details; present figures/limitations; write and defend the report | Separate the linear mechanism from the broader empirical proposal; keep unexplained supporting details open. |

A first setup can use y=f*(x)+ε, an explicit input/noise law, n≈100 training
examples, an independent evaluation pool, and feature counts around p=n.
Specify the nonlinear random-feature map and normalization. Reuse prefixes
of one maximum bank per seed. Direct Gaussian linear regression is a still
simpler preliminary illustration, but an adaptation rather than a
reproduction of this paper.

Study supplements: derive bias–variance with randomness explicit; prove
minimum-norm selection by null-space orthogonality; show noise amplification
along small singular values; investigate ridge's effect. Do not infer
that bias–variance identities fail under interpolation or that double
descent must appear in every finite experiment.

**Optional next milestone:** reproduce one documented random-feature
setting with a ledger of deviations, then decide whether to pursue a more
theoretical paper.

## Later branch: language-model self-assessment

Take this up after Route A if confidence and cognition remain compelling.
It is not another prerequisite block now.

Target: Kadavath et al.,
[*Language Models (Mostly) Know What They Know*](https://arxiv.org/abs/2207.05221)
(2022), and the authors'
[research summary](https://www.anthropic.com/research/language-models-mostly-know-what-they-know).
Separate correctness prediction for a proposed answer from question-level
knowledge prediction. Trained confidence heads make full-paper reproduction
a larger project than prompting a chat interface for a number.

Use four modules, then reassess the full-paper commitment:

1. **Language-model probability, 4–6 sessions:** tokens, next-token
   probabilities, sequence likelihood, length effects, sampling, minimal
   Transformer forward-pass vocabulary. Explain why an answer token's
   probability differs from the probability of factual correctness.
2. **Measurement/grading, 4–6 sessions:** choose one objectively graded task;
   define correctness, extraction, failures, splits, answer-order and
   prompt controls. Repeated samples from one question share a
   question-level unit; do not count them as independent questions.
3. **Narrow experiment, 4–6 sessions:** compare a constant base-rate
   forecast, one fixed elicitation protocol, and optional held-out
   recalibration. Evaluate proper loss, calibration, and discrimination;
   use paired/question-clustered analysis as appropriate. Record model
   identity/access date, prompts, decoding, and raw outputs.
4. **Interpretation and full-paper map, 4–6 sessions:** distinguish generic
   difficulty from model-specific information, inspect prompt-based
   alternatives, and map remaining sections/head-training experiments
   to missing prerequisites. The adapted experiment does not close
   full-paper understanding.

Use an inspectable small local model when available; choose API access
only when its capabilities and budget suit the protocol. Do not presume
token log probabilities or fixed model versions are available. No API
spending is needed for the first calibration syllabus.

Revisit [Project Anchored](https://apartresearch.com/sprints/projects/project-anchored-q4fn)
as a measurement case study after reading its report and inspecting
its design/data. Investigate ordinal scales, monotone transformations
and rank correlation where relevant, reporting versus performance, and
randomized order controls. Keep survey measurement, probability
calibration, and claims about mental states distinct.

## Keeping the project useful

After each six-session block, ask: Can I reconstruct more of the paper?
Can I explain a computation I previously could not? Is the question
interesting? Is the next gap specific enough to repair? Adjust scope
without sacrificing the protected mathematics routine or inventing a
completed research record.

The intended result is one deeply understood paper, modest executable
evidence, and an honest account of uncertainty. Let the next paper or
research question emerge from that understanding.
