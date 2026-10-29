# Project-guided AI study: choosing a first paper

Study plan for Jingchao Liu · revised 29 October 2026.

**Recommendation:** investigate **when a classifier's confidence can be
trusted**, starting with Guo, Pleiss, Sun, and Weinberger's
[*On Calibration of Modern Neural Networks*](https://proceedings.mlr.press/v70/guo17a.html)
(ICML 2017). Follow the [detailed syllabus](syllabus.md).
Begin with Session 1; no course needs to be completed first.

The near-term milestone is to understand one entire bounded paper: its
question, definitions, mathematics, experimental design, evidence, and
limitations, including the supplement. A small implementation supports
that understanding. A faithful reproduction is a subsequent, separate
milestone; an original contribution is optional.

## Project files and building the handout

- [Project overview and alternatives](README.md).
- [Detailed study syllabus](syllabus.md).
- [Session 1 printable handout source](session-01.tex).

From the repository root, run `make ai-session-01`. The PDF is generated
at `ai/projects/calibration/build/session-01.pdf`. In VS Code, open
`session-01.tex` here, build with LaTeX Workshop, and use its PDF preview.
Both build methods use this directory's `build/` folder. Generated PDFs
and auxiliary files remain local and are not committed.

## Why this fits the present starting point

The repository currently develops probability and conditional expectation,
MLE and Bayesian inference, loss and risk, held-out evaluation, least
squares, perceptrons, nearest neighbors, and k-means. Its PCA treatment
develops covariance and eigenvector geometry but leaves the PCA procedure
unfinished. The Naive Bayes classifier is also unfinished. These describe
the written notes, **not certified recall or completed study**. The
syllabus starts with a short diagnostic.

Calibration uses the probability, decision-theory, and evaluation material
immediately. The missing bridge—logistic/softmax models, gradients, a small
neural network, and elementary optimization—is substantial but bounded.
The analysis notes on differentiation and the chain rule offer useful
connections. Advanced topology, completed manifold theory, and a full
linear-algebra course need not precede the project.

The question also connects to Jingchao Liu's interests in cognition,
reasoning, and empirical research. It develops a transferable experimental
skill: distinguishing a measurable prediction from a tempting
interpretation. Classifier calibration alone does not establish
metacognition or awareness.

I would choose this before an LLM-only evaluation project because it
combines a precise statistical question with direct experience of model
training. It uses software-engineering experience while building the ML
evidence that the [career roadmap](../../../AI_RESEARCH_CAREER_ROADMAP.md)
identifies as still missing. This is a judgment about learning fit, not a
claim that calibration must become the eventual research specialization.

## A broader comparison

These choices extend beyond Apart sprints. Prerequisite load is relative
to the current notes. Compute estimates describe the proposed small
experiment rather than all experiments in a paper.

| Direction and first source | Connection to current study | Main missing pieces | First experiment and judgment |
| --- | --- | --- | --- |
| **1. Confidence and calibration — recommended.** [Guo et al., 2017](https://proceedings.mlr.press/v70/guo17a.html) | Conditional expectation, MLE, risk, classification, evaluation; connection to confidence judgments | Softmax, cross-entropy, backpropagation, small-model training; constrained optimization for the supplement | Fit a temperature to a frozen classifier; evaluate held-out probabilities. Small CPU experiment. Best balance of accessible mathematics, training practice, and a bounded first paper. |
| **2. Interpolation and double descent — strongest alternative.** [Belkin et al., 2019](https://www.cs.columbia.edu/~djhsu/papers/biasvariance-pnas.pdf) | Most direct continuation of least squares, rank, projection geometry, and generalization | Bias–variance decomposition, SVD/pseudoinverse, minimum-norm solutions, numerical conditioning; other model families add work | Vary random-feature count through the interpolation threshold. CPU experiment. Choose this if linear algebra is more compelling than confidence. See the [alternative syllabus](syllabus.md#alternative-b-interpolation-and-double-descent). |
| **3. Representation geometry and interpretability.** [Elhage et al., *Toy Models of Superposition*, 2022](https://transformer-circuits.pub/2022/toy_model/toy_model.pdf) | Eigenvector geometry, low-dimensional representations, reconstruction loss; connection to concepts in cognition | PCA optimization, rank bottlenecks, sparse distributions, ReLU networks, nonconvex training, additional geometry for later sections | Train a tiny sparse-feature reconstruction model and inspect weight directions. Small experiment, but the full long paper is a larger undertaking. Good second direction; its opening experiment alone is not full-paper understanding. |
| **4. Shortcut learning and distribution shift.** [Geirhos et al., 2020](https://arxiv.org/abs/2004.07780) | Sampling assumptions, representations, and generalization | Inductive bias, controlled interventions, neural networks; model-specific background for examples | Construct a spurious predictive feature; break its association at test time. Strong cognitive-science fit. The source is a broad perspective, so it gives a less bounded method-reproduction target. |
| **5. Language-model self-assessment.** [Kadavath et al., 2022](https://arxiv.org/abs/2207.05221) | Probability, calibration, empirical cognition and measurement | Token/sequence probabilities, prompting, sampling, task grading, ranking metrics, trained confidence heads | Compare correctness with an elicited confidence signal on objectively graded tasks. Strong eventual fit, but the complete paper reaches beyond a small API experiment. Follow calibration with this if interest persists. |

These are alternatives and later branches, not five simultaneous courses.
For now, select Route A (calibration). Reconsider after six sessions using
interest and actual difficulty rather than novelty or venue.

## First project: confidence without changing predictions

**Question:** can a frozen classifier's probability estimates improve while
its predicted labels stay the same?

Use synthetic predictions first, then a linear softmax classifier and one
small multilayer perceptron. Implement temperature fitting, evaluate on
data excluded from model selection and calibration, and investigate both
successful and unsuccessful calibration. These are learning demonstrations
on smaller models and data; they do not reproduce the original tables.

The selected paper compares post-hoc calibration approaches, including a
one-parameter temperature transformation. Read the
[main paper](https://proceedings.mlr.press/v70/guo17a/guo17a.pdf) and
[supplement](https://proceedings.mlr.press/v70/guo17a/guo17a-supp.pdf).
The [authors' repository](https://github.com/gpleiss/temperature_scaling)
explicitly says it is unmaintained and was written for PyTorch 0.3. Treat
it as historical implementation evidence; restoring its environment is
unnecessary for this project.

## Time and milestones

Reserve **2–3 afternoon/evening hours per study day**, with six study days
and one rest/flex day as an adjustable default. Keep the two protected
morning mathematics sessions in [the study routine](../../../STUDY_ROUTINE.md).
The project can occupy this applied block; Cornell, D2L, and statistics
readings supply the next needed concept rather than adding parallel quotas.

The syllabus proposes **36 sessions, approximately 72–108 focused hours**,
for the first paper, normally around six weeks at that cadence. These are
planning estimates, not a promise or deadline. Repeat sessions or insert
bridges when needed. Optional Weeks 7–8 develop reproduction and one
controlled extension after the understanding milestone.

- [ ] **Understand the problem:** construct examples separating accuracy,
  probability quality, calibration, and usefulness.
- [ ] **Reconstruct the mechanism:** derive the loss, gradients, and
  temperature objective; explain assumptions and boundary cases.
- [ ] **Understand the full selected paper:** complete the syllabus's
  section/figure/equation audit, supplement discussion, and oral defense.
- [ ] **Reproduce a specified result:** document the original setup and
  every deviation, then compare evidence. This milestone remains separate.
- [ ] **Optional extension:** investigate one prespecified question with
  an appropriate baseline and uncertainty analysis.

Understanding is demonstrated by reconstruction, implementation checks,
and critical explanation. Reading every page or producing an attractive
notebook is insufficient evidence by itself.

## Where Project Anchored now fits

Retain the original candidate:
[Project Anchored](https://apartresearch.com/sprints/projects/project-anchored-q4fn),
with its [code and data repository](https://github.com/Nick-is-building/Project-for-Digital-Minds-research-sprint-).
Apart identifies it as participant sprint work rather than an Apart
Research publication. Its anchoring-vignette question remains relevant to
measurement and experimental design. It is a possible later case study,
not the default first project or an authority for general conclusions.

After calibration, investigate how ordinal self-ratings differ from
probability forecasts, whether an anchor changes reporting or task
performance, and what randomized order controls identify. Read the report
and inspect the data before accepting its causal interpretations. The
[later-branch plan](syllabus.md#later-branch-language-model-self-assessment)
preserves this route without making a frontier-model API a prerequisite.

## Working method and current status

Start with a research question; learn the next required concept; return
to the paper or experiment. Keep rough questions in [scratch.md](../../scratch.md).
Only synthesize durable, checked insights into the existing concept-based
AI reference after discussion. Keep code and run records in a separate
experiments repository when implementation begins; no new infrastructure
is needed to start reading.

**Status:** recommendation and syllabus prepared. No session, paper review,
implementation, reproduction, or research result is recorded as completed.
