# Roadmap: from software engineering to frontier AI research

**Long-term ambition:** contribute original research as a Research Scientist at
OpenAI, Anthropic, or a comparable research lab.

**Pragmatic entry routes:** Research Engineer, ML/Research Engineer, research
infrastructure role close to an active science team, or a research fellowship.
A Research Engineer is not necessarily outside research; in some teams the
engineering/scientist boundary is deliberately porous.

**Status:** Planning document, drafted October 2026 from official job
descriptions. No steps below are marked as completed. Role descriptions,
openings, program status, and hiring criteria can change. This is a
capability roadmap, not a forecast of employment.

See [STUDY_ROUTINE.md](STUDY_ROUTINE.md) for the actual daily commitment,
the [Cornell tab](LEARNING_ROADMAP.html#cornell) for the current ML course, and
[AI notes](ai/README.md) for the concept-organized permanent reference.

## What the target roles ask you to demonstrate

| Path | Recurring requirements | Evidence to build |
| --- | --- | --- |
| Research Scientist | Original ideas or improved methods; choosing important problems; independent scientific judgment; experimental rigor; research outputs | One or more strong research contributions, e.g. a carefully argued replication-and-extension, public technical report, useful open-source research result, paper or collaboration |
| Research Engineer | Programming and complex systems; reliable ML code; research implementations, inference/training/evaluations; fast, trustworthy iteration | Working ML systems and experiments; tested code; results and analysis; optionally performance measurements or contributions to research tooling |
| Fellowship / residency | High learning velocity, self-direction, technical foundations, ability to prototype; some programs specifically welcome career changers | Evidence of curiosity and execution through a small original project, code, research writing, and strong application narrative |

**Read the postings rather than treating the job titles as fixed categories.**
Anthropic's Interpretability *Research Scientist* application asks for
publications/research outputs and explicitly suggests the corresponding
*Research Engineer* role if the applicant has none. Anthropic's
Interpretability *Research Engineer* listing welcomes candidates without
research experience. Its RL Research Engineer position explicitly says a
publication history is not required. In contrast, frontier-scale RL
science/engineering listings ask for original technical work and experience
training large models at scale.

Useful direct examples:

- [OpenAI Research Scientist](https://openai.com/careers/research-scientist-san-francisco/)
- [OpenAI Research Engineer](https://openai.com/careers/research-engineer-san-francisco/)
- [OpenAI RL/Reasoning Research Engineer/Scientist](https://openai.com/careers/research-engineerresearch-scientist-rlreasoning-san-francisco/)
- [Anthropic Research Scientist, Interpretability](https://job-boards.greenhouse.io/anthropic/jobs/4980427008)
- [Anthropic Research Engineer, Interpretability](https://job-boards.greenhouse.io/anthropic/jobs/4980430008)
- [Anthropic Research Engineer, RL](https://job-boards.greenhouse.io/anthropic/jobs/4613568008)
- [Anthropic Research Engineer/Scientist, Pre-training](https://job-boards.greenhouse.io/anthropic/jobs/4616971008)
- [Anthropic Research Engineer/Scientist, RL Frontiers](https://job-boards.greenhouse.io/anthropic/jobs/5438044008)

**Interpretation:** Strong general software engineering is an asset, but does
not itself establish model-training, ML experimentation, or original AI
research competence. Likewise, rigorous independent mathematics is valuable
but is not a substitute for empirical research output. A PhD is not listed
as a universal requirement across these roles; this does **not** make
Research Scientist a straightforward transition. Some specialized postings
prefer or request graduate credentials or a substantial research track record.
There is no guaranteed Research Engineer → Research Scientist promotion path.

## Existing strengths and missing evidence

**Existing strengths to leverage:**
- Experienced software engineer comfortable with complex software and
  independent study; likely able to ramp up programming faster than a
  complete beginner.
- Serious self-directed mathematical study and proof-writing; willingness to
  chase assumptions, edge cases, and derivations.
- A reusable Git/LaTeX note-taking workflow that can support careful
  research explanations and technical writing.

**Capabilities not yet established by the current notes:**
- Repeated end-to-end model training, debugging, and evaluation in PyTorch.
- Rigorous ML experiments (baselines, ablations, seeds, error analysis,
  statistical uncertainty, clean reporting).
- Reading and critically extending current papers in one research niche.
- A public original ML research artifact, active research collaboration,
  or ML-specific large-scale systems evidence.

Do not overclaim any of these. The next objective is to produce evidence,
not merely finish reading lists.

## Preserve the daily two-track math + AI structure

**Protected morning:** two independent 45–60-minute pure-math sessions,
currently Munkres *Topology* and *Analysis on Manifolds*. Continue these
both for mathematical interest and long-term foundational depth, regardless
of the day's AI project. Advanced linear algebra remains an eventual
subject. Do not commandeer these sessions for AI or sprint deadlines.

**AI afternoon/evening:** career-oriented work. Cornell CS 4780 is the
primary ML foundation course. A second, *complementary deep learning
theory* track is reasonable during the early theory sprint:
- Bishop, *Deep Learning: Foundations and Concepts*, is a good self-paced
  source. Or take an appropriate deep-networks course with substantial
  mathematical content.
- Avoid studying two essentially identical introductions or over-polishing
  two parallel sets of notes. Store durable ideas once in the existing
  concept-based `ai/` PDF.
- Learn targeted probability, matrix calculus, optimization, statistics,
  or information theory **just in time within AI time** without displacing
  systematic morning mathematics.
- Putnam is paused. Do not reinstate it as a daily requirement.

**Important separation:** Self-study of topology/advanced analysis can be
valuable even when it has no immediate high return for modern ML. The most
directly relevant ML math (matrix calculus, probability, linear algebra,
optimization, numerical methods, statistics) must also be learned actively
as needed within AI sessions.

## Capability stages and decision gates

These are **approximate review horizons, not deadlines**; progress is judged
by demonstrable independence, not page counts. The stages can overlap.

### Stage 1 — ML and deep learning literacy (roughly 0–2 months)

Main: Cornell CS 4780, choosing worthwhile exercises in regression,
classification, gradient methods, kernels, regularization, and
generalization. Second theory track: Bishop or a similarly rigorous
deep-learning course, moving toward neural networks, optimization and
backpropagation.

Evidence of progress:
- Derive central methods from the loss/objective rather than memorize
  equations; explain the assumptions and failure cases.
- Explain train/validation/test, overfitting, generalization, bias/variance,
  optimization versus statistical error.
- Work through gradient flow in a neural network, including dimensions
  and basic numerical stability issues.
- Read a modest ML paper and distinguish the research question, baseline,
  method, experiment, and limits.

**Exit signal:** Basic training and model-evaluation papers start to make
sense without a tutorial for every paragraph.

**Constraint on postponing practical work:** A time-boxed theory-only
emphasis is fine, but within roughly 6–8 weeks **do a small training and
evaluation experiment** (it need not become a full project). Anthropic's
guidance specifically recommends training a model, tuning hyperparameters,
and studying loss curves for experienced engineers crossing into research.

### Stage 2 — Modern deep learning + empirical competence (roughly 2–5 months)

Continue deep learning theory: attention, Transformers, language-model
objectives, representation learning, optimization, and evaluation.
Start reading paper figures, methods, and ablations in addition to deriving
the math.

Do one bounded, well-documented experiment:
- Train a small classifier or language model with PyTorch.
- Compare a baseline to a controlled variation (regularization, optimizer,
  learning rate, dataset size, or architecture).
- Record seeds, split protocol, validation/test metrics, failure cases,
  runtime and compute budget.
- Reproduce a result or report explicitly when it fails to reproduce.

**Exit signal:** Can independently run, debug, interpret, and report an ML
experiment. This is **not** a requirement to build production infrastructure
or train a frontier model.

Later implementation-heavy course option:
[Stanford CS336: Language Modeling from Scratch](https://cs336.stanford.edu/).
Its assignments cover Transformer implementation, systems, data, evaluation,
and alignment; it is deliberately too implementation-heavy for a casual
second *theory* course, so save it for the practical phase.

### Stage 3 — Choose a research niche + produce a public result (roughly 4–9 months)

Explore 2–3 frontier-relevant directions at a conceptual level; then
select **one** for a substantial attempt. Do not promise a publication.

Reasonable initial candidates:
- **Mechanistic interpretability:** investigate model features/circuits,
  compare interpretability methods, or test a clear hypothesis using
  small models and established tools. Particularly accessible for
  cost-conscious, hypothesis-driven independent work.
- **RL/reasoning and evaluations:** develop controlled environments,
  analyze training signals, reward pathologies, or model behavior.
  Important for OpenAI/Anthropic, but additional RL foundations required.
- **Training dynamics / efficient modeling:** study optimizers,
  generalization, architectures, scaling, or performance. Attractive
  mathematically, but substantial infrastructure may be needed for some
  questions.

Read 3–5 closely related papers and create a **replication plus extension**:
formulate a question, reproduce a baseline, change one meaningful
assumption, run ablations, report uncertainty/negative results, and
explain what the experiment can and cannot show.

Publish one polished artifact: reproducible repo, explanatory technical
write-up, figures, and sources. Research credibility comes from the
quality of the question and reasoning, not from a large codebase or the
word "research" in the title.

If interested in interpretability, Anthropic's especially relevant
[advice for engineers entering mech interp](https://transformer-circuits.pub/2025/april-update/index.html#so-you-want-to-work-in-mechanistic-interpretability)
recommends ML fundamentals, small training experiments, foundational
papers, and public mini-projects with tools like TransformerLens or NNSight.

### Stage 4 — Research track record and applications (roughly 6–18+ months)

Prepare a portfolio that answers the lab's key questions:
- Can you **produce a trustworthy experiment** rather than only implement
  a paper?
- Can you **identify a research question**, propose a sensible baseline,
  and improve or falsify an idea?
- Can you **write clean, reliable ML code** and communicate both positive
  and negative results?
- Can you contribute to larger codebases and collaborate effectively?

Search openings in **parallel paths**, not just one job title:
1. Research Engineer and mixed RE/RS roles in a fitting team.
2. Research-enabling infrastructure / tools / performance / evaluations
   roles when they offer genuine proximity to science.
3. Research fellowships/residencies where eligibility and timing fit.
4. Direct Research Scientist roles once the original-research evidence
   supports the claim.

A pure infrastructure role can be a sensible entry, but **research
proximity is not automatic**: evaluate whether its work actually involves
model experiments and collaboration with researchers, rather than assume
any role at a frontier lab leads to research.

Reevaluate every 4–6 weeks. Six months of study might yield the foundations
and the start of a compelling project; a competitive scientist application
may take materially longer, and selection at these labs is uncertain even
for strong candidates. Avoid promising a 6-, 12-, or 18-month conversion.

## Programs worth watching (status as checked October 2026)

- [OpenAI Residency](https://openai.com/residency/) — six months, welcomes
  nontraditional and transitioning scientists/engineers; **2026
  applications closed** at the time of review. Future cycles unconfirmed.
- [Anthropic Fellows — ML Systems & Reinforcement Learning](https://job-boards.greenhouse.io/anthropic/jobs/5183051008)
  — four months of full-time mentored empirical research, on a rolling
  basis; the listing indicates an expected **January 2027** cohort.
  It requires full-time availability and Python ability; ML/RL interests
  and project readiness matter. Confirm current status before applying.
- [Anthropic research and engineering openings](https://www.anthropic.com/careers/jobs?team=4002065008)
  — includes interpretability, RL, pretraining, model evaluations, and
  research infrastructure. Not every role has the same requirements.

Some OpenAI roles are based in San Francisco; several Anthropic roles list
New York City or remote-friendly arrangements. Evaluate relocation and
in-office expectations *before* investing heavily in a role-specific
application strategy.

## A lightweight recurring review

Every 4–6 weeks, ask:
- **Math:** Are both protected sessions still intellectually productive?
- **Theory:** What ML ideas can I now derive or explain without help?
- **Experiments:** What empirical claim have I actually tested, if any?
- **Research:** Could I describe one open question and a good baseline?
- **Career:** Which *specific* currently available role am I getting closer
  to, and what concrete evidence is still missing?
- **Allocation:** Is postponing implementation still improving learning,
  or has it become an avoidance strategy?

The goal is not to rush to finish courses. It is to convert a strong
engineering background and disciplined mathematical study into increasingly
credible **independent empirical research**.
