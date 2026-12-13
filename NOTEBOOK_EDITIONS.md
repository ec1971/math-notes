# Notebook purposes and exam-oriented exposition

**Working proposal — 12 December 2026**

This document records the discussion about Differential Equations notes and the wider Cambridge Part IA revision workflow. It supplements [AGENTS.md](AGENTS.md), [REVISION_WORKFLOW.md](REVISION_WORKFLOW.md), and [EXERCISE_WORKFLOW.md). The proposed future exam edition is not yet a separate maintained notebook.

## 1. Distinguish purpose from exposition

The key observation from Cambridge's [Examples of Solutions in Part IA](https://www.maths.cam.ac.uk/undergrad/pastpapers/example-ia-solutions) is that good exam answers focus on getting the important mathematics correct and precise, rather than elaborating every intermediate detail. Rigor is not verbosity.

There are three kinds of detail:

- Essential mathematical reasoning: hypotheses, decisive deductions, non-obvious calculations, exceptions and logical justification. Preserve these.
- Routine technical detail: familiar algebra, differentiation, reindexing and direct applications of established results. Normally omit these when readily reconstructible.
- Pedagogical detail: motivation, intuition, alternative derivations and explanations of a difficulty. Include these when they genuinely contribute to learning or future recovery of understanding.

Exam-level exposition is a **style of writing**, not necessarily a stage of learning. We can adopt it before the exam period without treating current learning as complete.

## 2. Purposes of the notebooks

| Notebook | Purpose | Content and use |
| --- | --- | --- |
| Py notebook | Live learning and exploration | Scratch work, questions, experiments, visualizations, tentative arguments, and incremental walkthroughs. |
| Learning edition (current TeX/PDF subject notebook) | A personal reference book for recovering understanding | Definitions, results, proofs, conceptual development, selected examples, explanations of actual difficulties, and distinctive insights. Compact by default, expanded when needed. |
| Exam edition (proposed; also called the problem-solving reference) | A practical reference for using and communicating mathematics | Precise results and conditions, standard methods, representative model arguments, problem types, exceptions and common pitfalls. Written at exam level of exposition. |
| Part IA Problem Solving Notes (existing) | Independent practice and revisiting | Selected exercise statements and non-revealing revisit reasons, formula sheet and transferable techniques. Keep its attempt-first and no-spoiler conventions. It is not yet the proposed exam edition. |

The learning edition teaches and preserves the mathematics. The exam edition operationalizes it. Consult the latter when the issue is how to apply a method; consult the former when the issue is why it works or when deeper understanding needs to be recovered.

## 3. Current stage: acquisition

Lecture notes **and example sheets** belong to the acquisition stage. Example sheets introduce new techniques and reveal gaps, not merely test knowledge already acquired. Do not start a separate exam-edition project or an extensive retroactive compression exercise merely because example-sheet practice has begun.

### Refined proposal: use exam-level exposition as the default now

Rather than choose between an expansive learning notebook today and a concise exam notebook later, write the core of new TeX/PDF material in exam-level exposition wherever appropriate, then expand selectively when the learner needs more explanation.

- Begin with a precise statement and a short, mathematically sufficient derivation or representative solution. Preserve the heart of the argument and necessary conditions.
- Add motivation, worked intermediate steps, diagrams, or a supplementary explanation when they resolve an actual difficulty, expose an important subtlety or preserve a non-obvious insight.
- Keep the core argument readable independently of supplementary detail when practical. A short remark or clearly marked supplementary passage may help; do not impose a mandatory two-layer template on every result.
- Do not compress away a difficulty that the learner has only recently resolved. If unsure whether an explanation will be useful later, retain it.
- Keep informal exploration in the py notebook and discussion where appropriate; preserve valuable explanations in the TeX/PDF learning edition when requested.
- Do not retroactively shorten existing chapters just to match this style. New work and requested local revisions can gradually adopt it.
- Apply established results directly in routine problems; explain or derive them again when requested, when their hypotheses are uncertain, or when the problem requires it.

This is a proposed refinement of the existing compact, essence-first guideline, not a demand to write timed exam answers during acquisition. The learner's understanding and independent attempts remain the priority.

### Example: scalar autonomous stability

For an equilibrium $C$ of $y'=f(y)$, with $f$ continuously differentiable near $C$, write $y=C+\\varepsilon$. Then

$$
\\varepsilon'=f'(C)\\varepsilon+o(\\varepsilon),\\qquad
\\tilde\\varepsilon(t)=\\varepsilon_0 e^{f'(C)t}.
$$

If $f'(C)<0$, $f$ points locally towards $C$ on both sides and the equilibrium is asymptotically stable. If $f'(C)>0$, it points away and the equilibrium is unstable. If $f'(C)=0$, the linear criterion is inconclusive; inspect the sign of $f$ or higher-order terms.

This is the compact core. The learning edition may additionally explain why time is held fixed in nonautonomous Taylor expansions, why the exact and linearized perturbations differ, and why a pointwise Taylor remainder need not justify a long-time approximation. Those explanations should not obscure the core result or be repeated in every application.

## 4. Future stage: exam period and consolidation

After completing the relevant lecture notes and example sheets, move into past-paper practice and consolidation. Archive the detailed learning edition **before** substantial compression, so that no valuable explanation is irreversibly lost.

Proposed archival mechanism: preserve an identifiable Git revision (a tag if practical) and a compiled PDF snapshot with subject, date and revision recorded. The archive is a frozen personal reference book, not a second edition to maintain. Agree the exact storage and tagging mechanism when the time comes; no archive has been created by this proposal.

Build the exam edition through active recall and past-paper practice rather than mechanically abridging every chapter. It may follow problem types rather than lecture order. Include precise statements, concise proofs where relevant, representative model solutions, method-selection criteria and pitfalls. Use the Cambridge worked solutions to calibrate exposition, not as an exhaustive syllabus or a source of prematurely revealed answers.

Revise the exam edition in response to actual performance. Consult the learning archive when a conceptual explanation is needed. Preserve the existing independent-practice problem log separately or decide later how to integrate it without revealing answers prematurely.

The acquisition/consolidation boundary remains intact even if much of the current learning edition is already written at exam standard. This should reduce future duplication and make consolidation more about selecting, reorganizing and applying knowledge than rewriting prose.

## 5. Editorial safeguards

- Do not confuse recognizing an argument with being able to reconstruct it independently.
- Be conservative about removing explanations of persistent misconceptions, subtle hypotheses, non-obvious motivation, or distinctive alternative arguments.
- Do not use word counts or reduction targets as a proxy for quality.
- Distinguish an exam-sufficient answer from a reference theorem that needs a more general justification.
- Preserve the learner's attempt-first workflow and existing source and notation conventions.

**Acquire generously; write precisely; consolidate selectively.** The ability to compress knowledge should be a consequence of mastery, not a prerequisite for it.
