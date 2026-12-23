# Writing operational mathematics course references

An editorial handbook for agents maintaining Jingchao Liu's mathematics references.

This is the authoritative guide for creating, rewriting, auditing and updating the **course reference / outline** (these names denote the same artifact). Read it before editing an outline. It complements the [Permanent Notes Editorial Handbook](PERMANENT_NOTES_GUIDE.md), which governs the full mathematical notebook, and [AGENTS.md](AGENTS.md), which governs the overall learning and repository workflow.

The standard is distilled from the complete eight-course Cambridge Part IA reference set. It applies to future courses, including Part IB, and to updates made as the learner's understanding develops. The references are intended to be extensive enough to be useful in actual problem solving and concise enough to be consulted quickly. The examples below are editorial calibrations adapted from our own material, not new mandatory course content or evidence of completed study.

> **The permanent notebook is where we develop the mathematics. The course reference is where we retrieve it, select the right tool, and put it to work. Compress the development, not the results, hypotheses, or decisive mechanisms.**

## Contents

1. [Purpose and boundaries](#1-purpose-and-boundaries)
2. [Source hierarchy and preparation](#2-source-hierarchy-and-preparation)
3. [Inventory and coverage audit](#3-inventory-and-coverage-audit)
4. [Organize for retrieval, not transcription](#4-organize-for-retrieval-not-transcription)
5. [The unit of writing: a mathematical tool](#5-the-unit-of-writing-a-mathematical-tool)
6. [Calibrating detail and compression](#6-calibrating-detail-and-compression)
7. [Definitions, theorems, proofs and counterexamples](#7-definitions-theorems-proofs-and-counterexamples)
8. [Algorithms, calculations, tables and examples](#8-algorithms-calculations-tables-and-examples)
9. [Subject-specific standards and worked editorial examples](#9-subject-specific-standards-and-worked-editorial-examples)
10. [Cross-course connections, provenance and exceptions](#10-cross-course-connections-provenance-and-exceptions)
11. [LaTeX, page design and navigation](#11-latex-page-design-and-navigation)
12. [The complete production and maintenance workflow](#12-the-complete-production-and-maintenance-workflow)
13. [Verification, publication and acceptance](#13-verification-publication-and-acceptance)
14. [Reference corpus and calibration exercises](#14-reference-corpus-and-calibration-exercises)

## 1. Purpose and boundaries

### 1.1 What the learner wants

An operational reference is a relatively detailed, course-wide mathematical cheat sheet: a condensed counterpart to the permanent notebook. It should contain the substantive mathematical results of the course and how to use them, together with the essence of the ideas, assumptions, arguments and examples that make those results reliable and memorable.

It should answer the following questions, on paper, without requiring the learner to search through several lectures:

- What precise result am I trying to recall? What does every symbol mean?
- Is this a definition, identity, inequality, existence theorem, classification, approximation, proof technique, algorithm, or physical law?
- Under exactly what hypotheses may I use it? What are the exceptional or degenerate cases?
- How do I recognize the structure of a problem that calls for it?
- How do I apply it to the information usually supplied in a problem?
- What intermediate quantity, substitution, estimate, construction or invariant is decisive?
- Why does this method work at the essential level? Can I reconstruct the argument if asked to prove it?
- What is the best alternative if the hypotheses fail or the standard method is inconclusive?
- What common mistaken inference does the theorem not justify?
- Where do I look in the permanent notes for the full development if I need it?

A reference must be rich enough that a learner can reopen it after a gap of months and solve a typical problem, or begin reconstructing an important proof, rather than merely recognise the name of the theorem. This is not a promise that a reference replaces learning, full proofs or mathematical judgement.

### 1.2 Artifact roles

| Artifact | Primary question | What it retains |
| --- | --- | --- |
| Lecture notes (Naylor) | What does the course teach? | Source sequence, scope and original exposition |
| Permanent notebook | What is true, why is it true, and how did I come to understand it? | Coherent theory, motivations, proofs, nontrivial details, clarifications, illustrative examples and accumulated understanding |
| **Course reference / outline** | Which result should I use, what are its conditions, and how do I use or recover it? | Precise statements, operational methods, decisive arguments, case distinctions, compact comparison examples and caveats |
| Exam solution | What constitutes a correct, economical answer to this particular problem? | Necessary justification and decisive computation for one task |
| Very short formula sheet | Which formulas are available at a glance? | Formulas only; inadequate as the default for our purposes |
| Interactive study or Python notebook | How can I understand or discover this? | Conversation, attempts, experiments, alternatives, provisional notes |
| Reconstructed lecture | How would this material be taught in a full lecture? | Expansive continuous explanation, motivation, demonstrations, examples |

Do not confuse these modes. A request for a reference does not authorize re-editing the permanent notes, rewriting lectures, supplying unsolicited solutions to example sheets, or marking study progress complete. A reference can be prepared in advance, as all eight IA notebooks were. The learner may not yet have learned the material. Label editorial coverage, actual study and confidence separately.

### 1.3 Design objectives in order of importance

1. **Correctness.** Every formula, theorem, example and inference must be mathematically justified at the stated level. A compact incorrect reference is worse than a long accurate one.
2. **Faithful coverage.** Account for all essential results, definitions, methods and exceptional situations in the selected course and relevant personal notes. Do not silently design a different syllabus.
3. **Operational usability.** The result must be usable, not merely listed. Preserve decision criteria, algorithms, input/output conventions, diagnostics and relevant examples.
4. **Reconstructibility.** Preserve the essential reasoning of important proofs and derivations, including the non-obvious intermediate step from which the rest can be recovered.
5. **Scanability and economy.** Use mathematical structure, hierarchy and grouping to reduce the cost of locating a result; remove repetitive development, routine arithmetic and unnecessary exposition.
6. **Consistency and polish.** Match the established printable reference design, notation and repository conventions.

Brevity is a consequence of removing redundancy, not a fixed word or page budget. The existing eight references vary in length with the courses. Never arbitrarily stop after a certain number of pages or force material onto a single spread. Nor should a reference grow into a second permanent notebook.

### 1.4 When the reference is successful

Imagine the learner has a new problem on a desk. Without already knowing the answer, they can find the relevant topic by the index or front-of-document method table, identify the appropriate theorem, check its conditions, set up the essential calculation, and then complete the derivation themselves. If the problem asks for a proof, a central construction or estimate should be recoverable. For subtleties or the full proof the permanent note remains available.

Two useful failure tests:

- **The flashcard failure.** The page states “Cauchy criterion”, “use variation of parameters”, “apply Stokes” or “diagonalize” but gives no conditions, mechanism or steps. The learner still has to reopen the course to act.
- **The duplicate-textbook failure.** The page reproduces every proof, every lecture example, elementary manipulations and extended motivation. The result is mathematically correct but no longer offers a faster way to find and apply the theory.

The reference lives between these two failures. Its unit of value is **usable mathematical knowledge**, not the number of words removed.

## 2. Source hierarchy and preparation

### 2.1 Default source policy for reference writing

For a reference **based on our permanent notebook**, the current permanent notes are the baseline: they represent the course as it has been consolidated, including useful learner additions, corrected statements and the chosen notation. Read them directly rather than guessing from a course name or using an outdated outline as a substitute.

For a complete new Cambridge course reference, additionally inspect Naylor's actual complete course PDF whenever available. Naylor anchors the intended syllabus and verifies that the permanent notes have not inadvertently omitted a topic or misrepresented the original statement. Our IA references were reconstructed against the lecture notes and supplemented from our prepared notebooks. The preferred ongoing workflow is therefore:

**Current permanent note (content and notation) → primary lecture (coverage and fidelity audit) → current outline (continuity and existing useful content) → selected supplemental sources only for genuine gaps.**

An explicit request changes this hierarchy. “Rewrite directly from Naylor” makes Naylor the primary drafting baseline; personal material is selectively integrated. “Use only my permanent notes” means do not import additional material from Naylor or another course. “Audit this outline without changing content” is not license to add the entire syllabus. Read the user's request carefully.

Do not assume the old outline is faithful merely because it is long. A true rewrite reconstructs the mathematical inventory from the correct baseline, regardless of old prose or ordering. Conversely, when updating after study, preserve the relevant user-added information already present in the outline.

### 2.2 Read these before drafting

1. Fetch the latest [AGENTS.md](AGENTS.md) from the live repository. Read this handbook. Read the permanent handbook for how full notes are constructed and the distinction between artifacts; follow its mathematical/expository standards where applicable, not its permanent-note layout rules.
2. Identify the actual task: new course, full rewrite, coverage audit, local update, formatting-only revision or source-alignment rewrite. Confirm the subject slug, intended scope, and output paths.
3. Retrieve the latest subject root file (usually `<subject>/main.tex`), inspect its chapter inputs, and read the relevant chapter sources **in full**. For a whole-course reference, this means every chapter, not just their headings. Include supplementary remarks, diagrams, definitions and worked examples, and locate the user's personal contributions.
4. Read the latest `outlines/<subject>.tex` if it exists. Inspect baseline PDF, previous structure, personal additions, formatting and the source edition stated on its first page. Verify whether it is already published. If the requested reference is genuinely new, do not invent an old version.
5. Read the complete intended primary lecture range if required by scope. Check title, lecturer/author if known, source version/date, printed page numbering and endpoint. Text extraction can lose symbols, superscripts, matrices, signs and figures: visually inspect suspicious pages and any important diagrams. Do not rely solely on keyword search or lecture bookmarks.
6. Read two or three reference topics whose mathematical structure matches the target, and one complete established reference's preamble and title/navigation. Use the [corpus map in §14](#14-reference-corpus-and-calibration-exercises) to choose. A prose summary of the corpus is insufficient calibration.
7. Consult the [supplementary Cambridge notes](https://academic.micfong.space/) or another established course source where useful for a specific gap, as permitted by AGENTS. Do not merge all proofs from several sources. Dexter Chua is an appropriate fallback where selected or required.
8. Retrieve the current [Makefile](Makefile) and [README](README.md) before publishing. If a connector cannot reach Git, use another authorized route, or report the limitation. Never imply current source alignment when only an old copy was available.

### 2.3 Resolving source discrepancies

The objective is faithful mathematics, not literal fidelity to a typo. If a lecture equation is inconsistent with its derivation, independently substitute, derive or compute a check. If the permanent note has a corrected result, preserve it. If there is a material ambiguity, state which interpretation is used and how you know; do not silently pick a different equation.

Example from [Differential Equations](outlines/differential-equations.tex), topic “Frobenius calculation at a regular singular point”: the stated ODE and the worked recurrence in Naylor do not agree. The reference identifies the equation matching the indicial calculation, works out the corresponding recurrence, and also records the indicial roots for the equation actually printed. This prevents a reader from applying a correct recurrence to the wrong ODE.

A reference rewrite may detect a mathematical defect in the permanent note. Correct the reference if the correction is established, and tell the learner where the discrepancy occurs. Do not silently edit the permanent notebook unless that was separately authorized. If the point cannot be resolved, mark it unresolved; omit any proposed unverified formula rather than imply a proof.

### 2.4 Traceability without clutter

On the opening page identify the actual source(s), edition/date if verified, scope, conventions about page references and status. If the permanent note is the primary source, say that. If Naylor was also used to check the full course, say so. Do not claim to have consulted Zhang, textbooks or exercise sheets not actually read.

Existing reference headings use a small “Naylor pp. …” line as a compact locator. Keep it when checked. It refers to *printed lecture pagination*, not the reference PDF's page number or the repository chapter label. If only the permanent note was consulted, point to its verified chapter/section instead; do not fabricate lecture page ranges. Discontinuous page ranges are appropriate if a topic consolidates several appearances. Do not copy lecturer theorem numbers into our title hierarchy.

Routine, standard definitions and identities do not require a citation after each line. Attribute material from a different source when it alters the expected course, when its provenance matters, or when there is an ambiguity. Mark genuinely supplemental or non-examinable material locally. A result that follows directly from two course results can be included as a useful consequence without pretending the lecturer stated it.

## 3. Inventory and coverage audit

### 3.1 Build a mathematical ledger before writing

Do not start by rewriting paragraph one and hope the final chapter fits. Read and inventory the whole scope first. For a complete course, record a working map of all chapters and subtopics, including the final short chapters, appendices and non-examinable asides. This is temporary working material; it is not a second outline to publish.

For each source unit record:

| Field | What to capture |
| --- | --- |
| Concept and source | Where in the permanent note/lecture? What is its role? |
| Definitions | Exact domain, notation, quantifiers, normalisation and conventions |
| Main results | Every substantive theorem, identity, formula, inequality, classification and bound |
| Conditions | Regularity, field, independence, connectedness, invertibility, nonzero parameters, sign conventions, boundaries, finite moments, convergence and scope |
| Proof / derivation | Which lemmas are used? What is the decisive construction or equality? |
| Recognition | What type of problem suggests this tool? What is the observable trigger? |
| Application | Input data, steps, intermediate variables, output and verification |
| Exceptions | Degenerate/boundary cases, failed converses, different parameter regimes |
| Examples | Which examples illustrate a genuinely different route, expose an obstacle or encode a reusable pattern? |
| Supplement / personal addition | What understanding or useful method exists in the notebook beyond the lecture? |
| Status | Proven, proof sketch, asserted, deferred, supplementary, explicitly non-examinable, unresolved |
| Destination | Section/topic, keep full statement, retain proof skeleton, consolidate, refer to permanent note for detail, or omit with reason |

Track every substantive unit even when two are merged. The ledger prevents accidental omissions caused by focusing on familiar topics. A page count is not a coverage check.

### 3.2 What normally must survive

- Every important definition needed to parse the rest of the course.
- Every substantive course result, including useful lemmas and significant corollaries, with accurate hypotheses and conclusions.
- Standard formulae and reusable identities; enough notation and assumptions to identify their exact meaning.
- Algorithms and construction recipes, including tests of applicability and failure cases.
- Important proof methods (not necessarily every complete proof).
- Classifications and conditions for each branch, with borderline/degenerate cases.
- Examples demonstrating genuinely different methods, not merely more numerical instances.
- Counterexamples to important false converses or hypotheses that are tempting to forget.
- Substantive personal additions with enduring reference value, even if absent from Naylor.
- Stated-only and non-examinable material, proportionate to its role and marked so the learner can distinguish it.

A lemma should not be discarded simply because it is called a lemma. “If two cosets intersect they are equal” is essential infrastructure for Lagrange, normality and quotients. An inconspicuous equality may be the key to an entire derivation. Conversely a half-page exercise involving only substitution of given values may reduce to one line or be unnecessary.

### 3.3 What may be compressed or omitted

- Routine algebra, arithmetic, differentiations and integrations when the setup determines them and no new technique is learned.
- Repeated proofs of equivalent versions after the common mechanism has been recorded.
- Duplicate worked examples and mundane applications of already represented procedures.
- Extended historical narrative, informal teaching dialogue, redundant motivation, decorative diagrams.
- Long proof details whose role is available in the permanent notes and whose absence does not prevent application or recovery of the central argument.
- Advanced sidelines that introduce no course-relevant new tool, unless the learner specifically asked to retain them.

Do not delete a result simply because its **proof** is long. The result and conditions still belong in the reference; include a skeleton or a pointer as appropriate. Do not delete a personal example merely because it is elementary if the example exposes a confusion the learner actually had.

### 3.4 Audit coverage at the end, not only at the beginning

Map the written topics back to the ledger. Every required item must have a destination or an explicit editorial reason not to reproduce it. Scan against the source contents and the actual body; check sections with few headings, examples containing a second theorem, end-of-lecture remarks, and the last chapter. Review tables against individual results to verify that consolidation did not silently eliminate a parameter regime.

For example, a complete DE reference is not done when it covers first- and second-order ODEs. It must also account for discontinuous forcing, higher-order recurrences, series methods, stationary points/Hessians, systems and the course PDE material. A VC reference cannot end with Stokes: conservation, gravity, Poisson/Laplace, uniqueness, point-source solutions and tensors are required. Probability includes branching, simulation and the historical geometric probability models, not just common distributions and CLT.

Check reverse fidelity too. Every new theorem in the reference should come from the notebook, the source, or an identified and justified consequence. Additional useful results do not excuse loss of original course results. Do not treat a recent earlier reference as an authoritative proof of exact coverage; consult actual sources when producing a new one.

## 4. Organize for retrieval, not transcription

### 4.1 Course architecture

The default hierarchy is:

1. **Opening page:** subject, Part/year or level, Course Reference, Jingchao Liu, brief source and scope information, searchable table of contents.
2. **Choosing a method:** a compact problem-to-tool table at the beginning of the body (or opening spread if it fits). Optional one-paragraph dependency map or integral/formula dictionary when it genuinely reduces lookup cost.
3. **Main sections:** course-wide conceptual units, broadly following the permanent notebook and primary lecture order. Names describe the mathematics, not “Lecture 11”.
4. **Topics:** small coherent clusters such as “Characteristic roots and complementary functions”, “Units, cancellation and linear congruences”, “Boundary data, uniqueness and Green's identities”.
5. **Local blocks:** definitions, results, boxed identities, argument skeletons, operational methods, examples, cautions, tables; use selectively.
6. **Optional final/checklist table:** only if it adds real comparison or serves as quick diagnostic. It may live at the front if that makes retrieval easier; do not duplicate every warning merely to have a conclusion.

Keep dependencies sensible even when the ordering is more operational than a lecture. Related results should be grouped, but a definition should be available before it is used. The course is not a random alphabetized collection, nor a prose condensation of each page. Cross-reference where the same result naturally serves two topics.

### 4.2 Choosing a section arrangement

Determine the subject's conceptual and algorithmic axes. An abstract course may naturally follow development of structures; an applied course may organize by problem type, geometry or source regime.

Examples of successful grouping in our references:

- **Numbers and Sets:** number theory separates divisibility, Bézout, modular solving and Chinese remainder, while countability collects construction and comparison methods. This makes arithmetic problems easier to locate than if every result remained under a numbered lecture.
- **DE:** separates homogeneous/forced equations, resonance/impulses, series solutions, systems and PDEs. A single source chapter may be divided into several operational sections.
- **Probability:** groups distributions in two lookups and brings the associated moment/generating-function identities near the methods that need them.
- **Analysis:** retains the dependency chain from completeness to continuity, differentiation, power series and integration; the main navigation task is theorem selection.
- **Vector Calculus:** explicit geometry and differential elements before integral theorems, coordinate calculus before Poisson problems, tensors as a final separate structure.
- **Dynamics:** organizes around force law, invariants, effective potential, particles/rigid bodies, frames and relativistic invariants.

Preserving the course spine avoids hiding material. Regrouping should solve an identified retrieval problem. Never force a source into an unrelated textbook organization or append an unfamiliar supplementary chapter simply for symmetry.

### 4.3 The opening method-selection table

The first column must describe a recognizable problem structure or given data, not just a theorem's name. The second should direct the reader to a concrete action. Use a handful of high-value categories, enough to cover the course's main uses. The table is a map, not a duplicate syllabus.

Poor:

| Topic | Method |
| --- | --- |
| ODE | ODE method |
| Vector calculus | Stokes |
| Eigenvalues | Compute eigenvalues |

Better (adapted examples):

| Problem structure | First approach |
| --- | --- |
| Recurrence expected to converge, limit unknown | Show invariant interval and monotonicity or verify Cauchy; only then take limit in recurrence |
| Constant-coefficient linear ODE with exponential, polynomial or sinusoidal forcing | Find characteristic roots; match trial to forcing and multiply by the appropriate power for resonance |
| Need image, kernel or solution set of a linear map | Row reduce; use pivot columns of original matrix for image, free variables for kernel; check compatibility |
| Find size of an orbit or conjugacy class | Identify acting group and stabiliser/centraliser; apply orbit--stabiliser |
| Closed surface flux | Try Gauss; verify smoothness throughout enclosed volume and outward orientation |
| Production threshold in a relativistic reaction | Compute invariant total four-momentum; compare centre-of-momentum energy to total final rest energy |

A good row helps choose a starting point without solving an actual exercise on behalf of the learner. Add page/section references if they can be generated reliably; use descriptive names, not fragile fabricated numbering.

### 4.4 Local navigation

Use a specific searchable title. “Diagonalization and similarity” is better than “Further results”. “Uniform continuity and Riemann integrability” is better than “Important proofs”. In each topic front-load definitions and conclusions so the reader does not need to read the entire proof to identify the relevant result. Group related identities with their shared conditions. Keep a caution at the operation it constrains, not in a distant endnotes section.

Do not put a full table of contents before every section or add gratuitous heading levels. A short bold lead-in such as **Method**, **Key argument**, **Example**, **Caution** can organize a few lines without creating a subsection. Use descriptive lead-ins (“Coalescing roots”, “Check the boundary”, “Extinction”) when more direct.

## 5. The unit of writing: a mathematical tool

### 5.1 The default pattern

A reference topic is not a rigid template. It should normally answer several of these functions, each as briefly as the mathematics permits:

| Function | Typical form |
| --- | --- |
| Set up | Introduce domain, variables, model and assumptions |
| State | Definition or theorem, important identities displayed |
| Explain | One important equality, proof mechanism or structural observation |
| Recognise | How this result is triggered by the problem |
| Apply | Algorithm, cases or construction steps |
| Verify | Residual, inequality, substitution, count or invariant |
| Warn | Condition or counterexample where misuse is plausible |
| Exemplify | A small application when the abstraction is not enough |

It is often natural to state a theorem, follow it with two sentences of argument, and then include a useful consequence. A direct formula may need only a one-line derivation. Do not mechanically write eight labelled subsections for every identity; functions can be combined. Omit redundant labels if the prose and displays already convey them.

### 5.2 A complete compact entry

Example adapted from [Numbers and Sets, “Units, cancellation and linear congruences”](outlines/numbers-and-sets.tex). The bare formula $x=a^{-1}b$ is insufficient because the coefficient need not be invertible.

**Linear congruence.** Let $n>0$ and $d=\gcd(a,n)$. Then

$$\bigl(\exists x\in\mathbb Z:\ ax\equiv b\pmod n\bigr)\quad\Longleftrightarrow\quad d\mid b.$$

More precisely, if $d\mid b$, divide *coefficient, right-hand side and modulus* by $d$:

$$\frac ad x\equiv\frac bd\pmod{n/d}.$$

The reduced coefficient is a unit if $n/d>1$, so use extended Euclid to invert it. If the reduced modulus is 1, every integer is a solution. With one reduced solution $x_0$, all solutions are $x=x_0+(n/d)t$, giving exactly $d$ distinct residue classes modulo $n$.

**Key argument.** $ax\equiv b$ means $ax+ny=b$ for some integer $y$. Bézout gives an integer solution exactly when $d\mid b$. If $d\mid b$, reduction preserves the equivalence and makes the coefficient coprime to the reduced modulus.

**Example.** $10x\equiv12\pmod{34}$ becomes $5x\equiv6\pmod{17}$; $5^{-1}\equiv7$, so $x\equiv8\pmod{17}$, namely $8,25\pmod{34}$.

**Caution.** Nonunits cannot in general be cancelled at the original modulus.

This entry includes the statement, mechanism, method, exception and a quick checkable example. It does not reprove Bézout, expand the Euclidean algorithm for 5 and 17, or list every integer representative. The proof of Bézout belongs in its own earlier topic and full permanent chapter.


### 5.3 The important distinction: statement, method, proof

Do not confuse:

- **Statement:** gives a criterion or guaranteed conclusion.
- **Proof mechanism:** explains why that conclusion follows (e.g. Bézout).
- **Method:** tells the reader what to do on actual inputs (e.g. reduce coefficient and modulus; invert).
- **Worked example:** confirms the method on concrete data, ideally illustrates an exception.

A proof can be elegant yet fail to tell the learner how to construct an object in practice. A recipe can work yet be difficult to trust or remember without its underlying identity. Provide both when they contribute different value.

### 5.4 A local scope rule

Every important mathematical display must be interpretable with the nearby text or an obvious earlier definition. Do not box a formula in isolation if it uses nonstandard notation, conditions or a sign convention defined only pages earlier. Prefer a short local reminder instead of a long duplicate definition. In a distribution table, for example, state which variable is the rate and which is the variance; in dynamics, distinguish angular momentum $L$ from specific angular momentum $\ell=L/m$ before effective potentials; in relativity, state metric signature and whether time coordinate is $ct$.

A proof sketch may refer to the previously established theorem by name. It may not appeal to a theorem from a later course as if it were already established in IA. If it is an allowed or stated theorem, mark that status.

## 6. Calibrating detail and compression

### 6.1 Allocate space by mathematical function

Do not aim at a fixed compression ratio, number of pages per lecture, or number of bullets per theorem. An elementary definition may take one line; the Frobenius method or classification of equilibria may need a page because a learner must make several decisions.

| Material | Retain in the reference | Usually leave to the permanent notebook |
| --- | --- | --- |
| Elementary notation | Definition, valid scope, one relationship | Historical discussion, repetitive arithmetic |
| Named theorem | Full hypotheses and conclusion; recognition cue | Repetition of definitions already nearby |
| Algebraic identity | Formula, conventions, useful derivation if not immediate | Every term of a routine expansion |
| Classification | Exhaustive cases, boundary cases and procedure | Several examples demonstrating identical cases |
| Existence theorem | Quantifiers, criterion, what it does not assert, proof mechanism | Lengthy supporting lemmas if separately indexed |
| Computational method | Input, steps, conditions, output, verification | Multiple nearly identical calculations |
| Proof technique | Trigger, construction or central estimate, closure of logic | Routine substitutions and prose transitions |
| Physical model | Assumptions, governing law, sign/unit conventions, conserved quantities | Descriptive background without operational value |

### 6.2 Three levels of argument

1. **Result only:** immediate algebra, routine definitions, elementary differentiation rules. Include nearby conditions.
2. **Result plus key argument:** the default for important theorems whose proof is substantially longer but has a memorable central mechanism. Keep enough steps to reconstruct it.
3. **Compact complete proof:** short proofs, standard techniques likely to be used again, and propositions where compressing further would omit the essential logical difficulty. In proof-heavy courses this should be common.

A one-sentence proof may be longer than a full display chain in terms of mental effort. Prefer explicit intermediate expressions if they prevent guessing the central step. For example, to show why eigenvectors of a Hermitian matrix corresponding to different eigenvalues are orthogonal, write the two evaluations of the same inner product and the resulting implication, not merely "by Hermiticity".

### 6.3 What to compress first

Remove duplicate motivation, repeated definitions, repeated worked examples, routine algebraic manipulation and step-by-step narrative that was useful on first encounter but is unnecessary for retrieval. Preserve every mathematical dependency used to reach a nontrivial conclusion. Replace repetitive application prose with a worked formula, explicit checklist or a small comparison table.

A good test: could the learner recover the missing steps by routine computation, or would they have to invent an important new argument? Only the former may safely be omitted. If the answer depends on spotting a clever substitution or constructing a particular set, that step belongs in the reference.

### 6.4 The operational completeness test

Take one representative exercise for each major method, without solving the entire sheet in the outline. Pretend the textbook is unavailable. Does the proposed entry give the initial setup, the correct branch of the method, and a way to recognize a valid answer? If it merely names the method, make the entry richer. If it solves three versions of essentially the same problem, compress.

For a proof-based exercise, the corresponding test is whether the reader can recover the architecture of the argument: starting hypotheses, a useful constructed object, key bound or equality, and what must finally be established. The reference need not make all novel questions routine.

## 7. Definitions, theorems, proofs and counterexamples

### 7.1 Definitions and quantifiers

Definitions are operational specifications. State the domain, quantifier order, and dependent variables. Never shorten a definition in a way that changes its logical strength.

**Example (Analysis IA).** The phrase "as $x$ approaches $a$, $f(x)$ approaches $L$" is useful intuition but not a definition. For a function on $D\subseteq\mathbb R$ and an accumulation point $a$ of $D$, record

$$\forall\varepsilon>0\ \exists\delta>0\ \forall x\in D:\quad 0<|x-a|<\delta\implies |f(x)-L|<\varepsilon.$$

To disprove the limit it suffices to obtain a fixed $\varepsilon_0>0$ for which every $\delta>0$ admits an $x\in D$ violating the conclusion while satisfying the punctured-neighbourhood condition. For continuity at $a\in D$, use $f(a)$ for $L$ and the ordinary neighbourhood condition. A compact negation and the distinction between limit and continuity are more valuable than several easy examples of substituting continuous functions.

**Example (Groups).** Define normality by $gHg^{-1}=H$ for every $g\in G$, not by commutativity. Include equivalent left/right coset and conjugation conditions when established. For checking normality, test conjugation by generators where appropriate, or use a course result such as index two or the kernel of a homomorphism; distinguish a sufficient criterion from a definition.

### 7.2 Theorem statement discipline

- Name the mathematical objects and the domain.
- Put the required conditions before the conclusion, or immediately next to it.
- Distinguish finite from infinite, real from complex, local from global, existence from uniqueness, and necessary from sufficient.
- State equality cases if supplied and mathematically useful.
- Preserve all branches of iff results.
- Avoid vague phrases such as "under suitable conditions", "usually", and "we can always" unless the exact conditions appear immediately nearby.
- If the source theorem assumes smoothness, integrability, regular boundaries or simply connected domains, preserve those assumptions, even if some textbook exercises make them implicit.

**Bad:** "A continuous function attains a maximum."

**Better:** A real continuous function on a nonempty compact interval $[a,b]$ attains its minimum and maximum. For the proof via sequences, first establish boundedness (otherwise take points where $|f(x_n)|>n$ and extract a convergent subsequence). Then approximate the supremum by function values, extract a subsequence of the corresponding points, and pass to its limit by continuity. Compactness supplies the point inside the domain. Contrast $f(x)=x$ on $(0,1)$.

### 7.3 Preserve the engine of the proof

A proof skeleton is an ordered sequence of deductions, not a list of theorem names. For an equality of sets, preserve the two inclusions or a chain of equivalent membership statements. For an existence proof, preserve the object constructed and why it satisfies the specification. For a uniqueness proof, explicitly start with two candidates and identify the equality that forces them to coincide.

**Example (Numbers and Sets, uncountability).** To prove $\mathcal P(\mathbb N)$ is uncountable, suppose $A_1,A_2,\ldots$ lists its members; construct $D=\{n\in\mathbb N:n\notin A_n\}$. Then $D$ differs from $A_n$ at $n$ for every $n$, a contradiction. Keep the construction. "Apply diagonalisation" supplies almost no reusable value.

**Example (Groups, quotient operation).** If $H\trianglelefteq G$ and $g'=gh_1$, $k'=kh_2$ with $h_1,h_2\in H$, then

$$g'k'=gk(k^{-1}h_1k)h_2\in gkH.$$

Thus $(gH)(kH)=gkH$ does not depend on representatives. The conjugated middle factor is the reason normality enters. A long explanation of elementary associativity is not needed adjacent to this mechanism.

**Example (Vectors and Matrices).** If $A=A^\dagger$, use $v^\dagger Av=\lambda v^\dagger v$ and its conjugate to deduce $\lambda\in\mathbb R$ for $v\ne0$. For eigenvectors $v,w$ with real eigenvalues $\lambda,\mu$, the evaluations $v^\dagger Aw=\mu v^\dagger w=\lambda v^\dagger w$ give orthogonality when $\lambda\ne\mu$. These are short enough to retain intact.

### 7.4 Counterexamples and failure modes

The most useful counterexamples distinguish similar claims. Include them where a plausible but incorrect converse or relaxation of hypotheses is likely.

| Tempting false claim | Minimal corrective example |
| --- | --- |
| A bounded sequence converges | $(-1)^n$ |
| Terms tending to zero imply series convergence | Harmonic series |
| Zero determinant means no solutions to $Ax=b$ | $A=0$, $b=0$ has every vector as a solution |
| Full algebraic multiplicity gives full eigenspace dimension | A nontrivial $2\times2$ Jordan block has one eigenvector direction |
| Disjoint events are independent | Disjoint events of positive probability are dependent |
| Any curl-free field on its domain is a gradient | The planar angular field on the punctured plane has nonzero loop integral |

Do not flood a reference with pathological constructions. Choose a minimal example that exposes the condition. If a failed hypothesis does not automatically force failure of the conclusion, state that limitation: a non-simply-connected domain does not make every curl-free field nonconservative; rather, the local differential test alone is insufficient.

### 7.5 Proofs that should not be telescoped into a name

In mathematical analysis, "by an epsilon argument" is almost always too short unless the necessary estimate is already displayed. In abstract algebra, "well-defined" is not an explanation unless representative independence is shown. In inequalities, preserve the actual choice of constant or index when it is non-obvious. In existence and uniqueness arguments for differential equations, preserve the distinction between the theorem's assumptions and the technique used to construct a solution.

## 8. Algorithms, calculations, tables and examples

### 8.1 A method must have an interface

Write a calculation procedure as if specifying an interface:

- **Input:** what quantities or data are supplied?
- **Preconditions:** what must be checked before choosing the method?
- **Core steps:** actual operation, in order, including branch decisions.
- **Output:** what object or number has been found, and in what form?
- **Check:** what invariant, equation, boundary condition or limit verifies it?
- **Fallback:** what to try if no applicable branch of the method exists.

Don't explicitly print these six labels every time; use them as an internal check. For simple methods, combine the specification in two or three lines.

### 8.2 Example: diagonalisation

**Input:** a square matrix $A$ over a specified field.

1. Solve $\det(A-\lambda I)=0$ in the field.
2. For each eigenvalue, solve $(A-\lambda I)v=0$ and find a basis of the eigenspace.
3. Add the eigenspace dimensions. If that sum equals $n$, concatenate their bases as columns of $P$; order the eigenvalues in $D$ accordingly.
4. Check $AP=PD$. Since $P$ is invertible, $A=PDP^{-1}$ and $A^k=PD^kP^{-1}$ (negative powers only when $A$ is invertible).

For a Hermitian matrix, choose an orthonormal basis within each repeated eigenspace; distinct eigenspaces are orthogonal. Then $P^{-1}=P^\dagger$. For a real symmetric matrix the same procedure can be carried out over $\mathbb R$ with $P^T$.

**Why the order matters:** the $j$th column of $AP$ is $Av_j$, while the $j$th column of $PD$ is $\lambda_jv_j$. This verifies the construction without first multiplying out an inverse.

**Contrast:** $\operatorname{diag}(2,2,3)$ is diagonal despite a repeated root; $\begin{pmatrix}2&1\\0&2\end{pmatrix}$ has algebraic multiplicity 2 but eigenspace dimension 1. A repeated eigenvalue alone determines neither success nor failure.

This is a complete operational entry. A laborious computation of a general cubic and inverse matrix is not necessary to illustrate it.

### 8.3 Method-selection tables

Use a table when multiple methods concern the same kind of input and choosing among them is the task. Columns should be parallel: signal, action, condition or outcome. Include an inconclusive branch if applicable.

| Series with nonnegative terms | Try | Decision / limitation |
| --- | --- | --- |
| Comparable to $n^{-p}$ | Comparison or limit comparison | $p>1$ converges, $p\le1$ diverges; limit comparison requires a positive finite limit |
| Products, factorials, exponentials | Ratio test, when ratios defined eventually | Limit below 1 converges; above 1 diverges; 1 inconclusive |
| Terms raised to the $n$th power | Root test | Same thresholds |
| Ultimately decreasing nonnegative terms with accessible integral | Integral test | Compare tail with improper integral; state monotonicity conditions |

For signed series, explicitly distinguish absolute convergence and conditional convergence; record the alternating-series test separately with monotonicity and limit zero. A ratio/root limit of 1 is not evidence of divergence.

Tables should not be used to squeeze long proofs into tiny type. A case with a nontrivial argument can refer to the nearby entry carrying it. Do not repeat a full table verbatim at the front and inside a later topic; the front table should navigate, the local table should execute.

### 8.4 Worked example policy

Retain examples that reveal something not obvious from the statement: an exceptional case, a nontrivial choice of substitution, a useful shortcut, a typical combination of results, or an instructive failure.

A compact example may have four elements: input, decisive transformation, answer, interpretation/check. For a homogeneous matrix problem, these may be just two display lines and one sentence. For a genuine multi-step method, include a few labelled steps. Numerical choices should make the technique visible, not bury it in arithmetic.

Avoid unnecessarily elaborate new exercises. Example sheets are useful for selecting recurring methods; their solutions belong in exercise notes. If an illustrative calculation is newly added, verify it independently and state that it is an illustration rather than implying Naylor supplied it.

## 9. Subject-specific standards and worked editorial examples

The eight following sections demonstrate how the same editorial standard adapts to different styles of mathematics. They are not mandatory templates or exhaustive tables of contents for future subjects. Use the linked existing references as the primary calibration corpus; use current permanent notes to confirm the exact scope, notation and source assumptions before reusing an example.

### 9.1 Numbers and Sets — logical constructions and discrete arithmetic

This subject demands precise definitions and proof patterns as much as computational recipes. Retain logic and quantifiers, methods of proof, equivalence relations and partitions, functions and cardinality, integer arithmetic, prime factorisation, congruences, arithmetic functions, real-number properties and course-specific combinatorial material at their actual places in the notebook.

- **Definitions:** express injectivity, surjectivity and equivalence relations using correct quantified statements. When useful, retain domain/codomain effects.
- **Proof tools:** give the shape of induction (base, inductive hypothesis, inductive step), contradiction, contrapositive and extremal arguments. Explain which quantity is being inducted on.
- **Arithmetic:** put divisibility and Bézout near gcd computation, invertibility, linear congruences and CRT. State whether the moduli are positive and pairwise coprime.
- **Cardinality:** distinguish injections, surjections and bijections; preserve the construction underlying countability and diagonalisation.
- **Examples:** select cases where non-coprimality or the domain of a function changes the conclusion.

**Editorial example — CRT.** Rather than "solve each congruence using the Chinese remainder theorem", provide actual construction: for pairwise coprime positive moduli $n_i$, let $N=\prod_i n_i$, $N_i=N/n_i$, and choose $u_iN_i\equiv1\pmod{n_i}$. Then

$$x\equiv\sum_i a_i u_i N_i\pmod N$$

is the unique class satisfying $x\equiv a_i\pmod{n_i}$ for each $i$. At modulus $n_i$ every other summand vanishes. Uniqueness follows because a difference is divisible by each pairwise coprime modulus. With noncoprime moduli do not apply this formula blindly: for two congruences compatibility requires $a_1\equiv a_2\pmod{\gcd(n_1,n_2)}$, and a compatible system has a unique class modulo their lcm. Include this extension only if established or marked as a supplement. This is richer than a theorem name but much shorter than a full lecture on its proof.

### 9.2 Groups — structure, action and proof architecture

The reference must not turn group theory into a catalogue of abstract words. Explain how to use a structural result to reduce a problem to a smaller calculation. Include finite groups, explicit examples, permutation representation, subgroups, cosets, homomorphisms, quotient groups, actions and the course's classification and geometric results as applicable.

**Editorial example — orbit, stabiliser and counting.** For a finite group $G$ acting on $X$ and $x\in X$,

$$\operatorname{Orb}(x)=\{g\cdot x:g\in G\},\qquad G_x=\{g:g\cdot x=x\},\qquad |\operatorname{Orb}(x)|=[G:G_x].$$

Key mechanism: $g\cdot x=h\cdot x$ iff $h^{-1}g\in G_x$ iff $gG_x=hG_x$. Thus the orbit corresponds to the left cosets of the stabiliser. Use the stabiliser if it is easier to count than the orbit; use the orbit size to recover the stabiliser order in reverse. For the conjugation action on $G$, replace the stabiliser by the centraliser $C_G(x)$; orbit sizes are conjugacy class sizes. A class equation is obtained by partitioning $G$ into these orbits, with singleton classes exactly the central elements.

**Editorial example — first isomorphism theorem.** For a homomorphism $\varphi:G\to K$, let $N=\ker\varphi$. The kernel is normal; $G/N\cong\operatorname{im}\varphi$ via $gN\mapsto\varphi(g)$. Well-definedness and injectivity are both encoded by $\varphi(g)=\varphi(h)\iff h^{-1}g\in N$. Surjectivity is onto the image, not necessarily onto $K$.

**Selection cues:** use Lagrange for possible orders of subgroups/elements, not to assert a subgroup of every divisor order exists; use kernel/image for homomorphisms; use orbit-stabiliser for transitive motion; use conjugation to organise classes and test normality; use direct products and decomposition results only under their hypotheses.

For symmetry groups use compact named presentations or generator relations where established, and a small geometric interpretation to identify multiplication order. Tables of the entire Cayley table should usually give way to a presentation and calculation rules if these suffice.

### 9.3 Vectors and Matrices — geometric interpretation meets computation

Keep definitions and actual matrix identities, vector and matrix conventions, complex conjugation and inner product distinctions, geometric interpretation, elimination, determinants, eigenspaces, diagonalisation and course-specific applications. Link the columns of a matrix to the images of basis vectors; never let multiplication, similarity, and change of basis become disconnected formulas.

**Editorial example — linear systems.** For $A\in\mathbb F^{m\times n}$, $Ax=b$ is soluble iff $b\in\operatorname{im}A$, equivalently the augmented and coefficient matrices have equal rank (when rank has been established). If $x_0$ is one solution, all solutions are $x_0+\ker A$, since $A(x-x_0)=0$. Uniqueness requires the kernel be trivial. Row-reduce $[A\mid b]$, reject an inconsistent row, take free variables as parameters, and solve for pivots. In the square invertible case the unique solution is $A^{-1}b$. Interpret geometry from dimension and consistency rather than determinants alone.

**Editorial example — determinant computation.** Keep the three distinct row effects: adding a multiple of another row leaves determinant invariant, swapping rows changes sign, scaling one row multiplies it by the scale factor. For triangular matrices multiply the diagonal. To compute a determinant by elimination, track every swap and scaling; for solving a system these factors are irrelevant, but for evaluating its determinant they are essential. Preserve cofactor/adjugate identities using the actual transposition convention; include Cramer's rule if covered, with nonsingularity.

**Reference density:** diagonalisation merits a full procedure as in §8.2; an elementary component expansion can be reduced to a one-line indexed identity. For Einstein notation, specify whether repeated indices sum, the role of free indices, and available Kronecker/Levi-Civita identities. Keep the contraction engine of an index proof, not every expansion.

### 9.4 Differential Equations — a branching toolbox, not just solution formulas

Organise by equation type, initial or boundary conditions, linearity, order and coefficients; make method selection prominent. Preserve first-order separable and linear methods, higher-order homogeneous and forced equations, phase and stability, series solutions, difference equations and the course-specific applications in the actual permanent notebook. A list of named solution methods alone is particularly inadequate here.

**Editorial example — constant-coefficient forcing.** Let $L=aD^2+bD+c$, $P(m)=am^2+bm+c$, $a\ne0$. The identity

$$L[e^{mx}u]=e^{mx}\{au''+P'(m)u'+P(m)u\}$$

explains resonance. For a forcing $e^{mx}q(x)$ with polynomial $q$ of degree $k$, choose $u=x^sQ_k(x)$ where $s$ is the multiplicity of $m$ as a root of $P$ (zero if not a root); choose coefficients by substitution. For sine/cosine forcing, apply the same rule to the complex exponential if consistent with the course approach, then take the real or imaginary part. For real sinusoidal trials include both sine and cosine unless the structure justifies otherwise. Add the general homogeneous solution and impose initial conditions last. Check by applying $L$.

A useful local table distinguishes real distinct roots, repeated roots and complex-conjugate roots of $P$ for the homogeneous equation; a separate forcing table distinguishes exponential, polynomial and trigonometric forcings, with the resonance multiplier. Do not hide the common derivation behind a table of memorised tricks.

**Editorial example — jumps.** Under the usual piecewise-smooth assumptions for $ay''+by'+cy=f(x)+J\delta(x-x_0)$ with constant $a\ne0$ and locally bounded ordinary forcing $f$, absence of a $\delta'$ term gives $[y]=0$, and integrating across $x_0$ gives $a[y']=J$. Use $y(x_0^+)=y(x_0^-)$ and $y'(x_0^+)=y'(x_0^-)+J/a$ as the initial data for the next interval. Ordinary finite step forcing instead preserves both $y$ and $y'$, though $y''$ need not be continuous. Distinguish impulses in first-order equations, where the solution itself can jump. Retain exact conventions if the course uses a different normalisation.

**Perturbation notation.** Follow AGENTS: write the exact perturbation as $\varepsilon$ and the solution of its linearized equation as $\tilde{\varepsilon}$, with matching initial data. Keep the exact equation distinct from its leading-order approximation; do not turn an approximate stability test into an exact equality.

**Editorial example — series method.** Explain how to detect ordinary vs regular singular points, identify which powers of the independent variable align, obtain the indicial polynomial, solve its roots, and derive the recurrence. Preserve the smallest-power coefficient and the conditions under which division by a recurrence coefficient is permitted. Do not promise two independent Frobenius solutions in the integer-difference or repeated-root cases; record the actual course theorem and recovery procedure. The key step is coefficient alignment, not several pages of routine coefficient arithmetic.

### 9.5 Analysis IA — reconstruction of rigorous arguments

This is a proof-heavy reference. Compress motivation and repeated applications, not quantifier order, important inequalities or the distinctive constructions. Retain sequence and series tests, completeness tools, continuity, differentiation, Taylor expansions, power series, and integration results as established. Where results are related, arrange them as a short chain of implications rather than an alphabetical list.

**Editorial example — convergent versus Cauchy.** Write the definition of both precisely. Convergence implies Cauchy by $|a_n-a_m|\le|a_n-L|+|a_m-L|$ and the $\varepsilon/2$ choice. In $\mathbb R$, prove the converse by boundedness, Bolzano–Weierstrass and the Cauchy criterion: a Cauchy sequence is bounded, so it has a convergent subsequence; for large $n$ select a subsequence term with sufficiently large index close to the limit, and split the distance by the triangle inequality. The second step uses completeness of the reals; it is not a purely formal fact about arbitrary metric spaces. This short proof is useful whenever one must establish convergence without knowing the limit.

**Editorial example — Taylor.** Give the polynomial and precise remainder, with the exact hypotheses adopted in the permanent notes. For instance, with sufficiently many derivatives and Lagrange's theorem applicable on the interval between $a$ and $x$,

$$f(x)=\sum_{k=0}^n\frac{f^{(k)}(a)}{k!}(x-a)^k+\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}.$$

If $|f^{(n+1)}|\le M$ on that interval, the error is at most $M|x-a|^{n+1}/(n+1)!$. To prove convergence to the Taylor series, show the remainder tends to zero; differentiability of every order alone does not imply analyticity. Distinguish finite Taylor estimates from formal power-series operations.

**For integration:** retain the partition/darboux/Riemann-sum conventions actually used, sufficient integrability criteria, and the fundamental theorem's distinct directions. Explain what continuity guarantees versus what merely integrability guarantees. Unify estimates through their actual controlling quantities (suprema, mesh, oscillation).

### 9.6 Probability IA — models, support and conditioning

Every distribution entry needs its support, parameters and convention, mass/density, key moments and transform if part of the course, plus recognition cues. For the geometric law explicitly distinguish trial count starting at 1 from failure count starting at 0; for exponentials distinguish rate from mean. A table of unlabelled formulas is not usable.

**Editorial example — conditional probability and independence.** State $\mathbb P(A\mid B)=\mathbb P(A\cap B)/\mathbb P(B)$ for $\mathbb P(B)>0$. Bayes with a partition $B_i$ of positive probabilities and event $A$ of positive probability is

$$\mathbb P(B_i\mid A)=\frac{\mathbb P(A\mid B_i)\mathbb P(B_i)}{\sum_j\mathbb P(A\mid B_j)\mathbb P(B_j)}.$$

Use it when reversing an observation conditional on an unknown category. Independence is a factorisation criterion; mutually exclusive positive-probability events cannot be independent. Pairwise independence does not establish mutual independence; the standard finite counterexample should be kept if present in the course.

**Editorial example — random sums.** If $N$ is nonnegative integer valued, independent of i.i.d. nonnegative integer summands $X_i$, and $S=\sum_{i=1}^N X_i$ (empty sum zero), then conditioning yields

$$G_S(z)=\mathbb E[G_X(z)^N]=G_N(G_X(z))$$

for pgfs, for instance on $0\le z\le1$. With finite appropriate moments, $\mathbb E S=\mathbb E N\,\mathbb E X$ and $\operatorname{Var}S=\mathbb E N\operatorname{Var}X+\operatorname{Var}N(\mathbb E X)^2$. Show the conditional mean/variance $N\mu,N\sigma^2$ before the total mean/variance equations. Do not assume that variance adds for arbitrary dependent summands.

**Editorial example — CLT.** Under the i.i.d. finite nonzero variance assumptions of the elementary theorem, standardise a sum by $n\mu$ and $\sigma\sqrt n$, or a sample mean by $\mu$ and $\sigma/\sqrt n$. Convert events to normal cdf inequalities. Distinguish limiting distribution from exact finite-sample normality, and law of large numbers from CLT fluctuation scales. For branching processes retain the fixed-point mechanism and the smallest fixed-point selection; avoid an unconditional extinction claim when deterministic one offspring is possible.

### 9.7 Vector Calculus — geometry, measures and the right integral theorem

Make the field type, dimension, integration region and orientation prominent. The reference should distinguish scalar integration, circulation, flux and volume, not treat all integrals as the same pattern. Keep changes of coordinates, coordinate scale factors, gradient/divergence/curl, differential identities, potential fields, integral theorems, tensors and physical applications in their actual course scope.

**Editorial example — surface integration.** For a regular parametrisation $r(u,v)$,

$$dS=|r_u\times r_v|\,du\,dv,\qquad d\mathbf S=\pm(r_u\times r_v)\,du\,dv.$$

The sign is fixed by the required orientation. Scalar surface integral uses $dS$; flux of $F$ uses $F\cdot d\mathbf S$. For $z=f(x,y)$ upward, take $d\mathbf S=(-f_x,-f_y,1)\,dx\,dy$; the scalar element has magnitude $\sqrt{1+f_x^2+f_y^2}$. Do not multiply by a second Jacobian or normalise the vector area element when already using its magnitude as part of the integral.

**Editorial example — Gauss and Stokes decision table.**

| Desired integral | Replacement under theorem's regularity hypotheses | Check first |
| --- | --- | --- |
| Outward flux over closed $\partial V$ | $\iiint_V \nabla\cdot F\,dV$ | Field regular throughout enclosed volume; outward normal |
| Circulation around oriented $\partial S$ | $\iint_S(\nabla\times F)\cdot d\mathbf S$ | Compatible boundary orientation; admissible spanning surface |
| Line integral of a gradient | $\phi(B)-\phi(A)$ | Actual potential on path/domain |

If Gauss encloses a singularity, excise a neighbourhood and account for its inner boundary flux; the standard theorem cannot be used across the singular point. If comparing spanning surfaces for Stokes, ensure no excluded singularity invalidates the chosen surface. For a curl-free field, a suitable simply connected domain supports global potential existence under the appropriate regularity hypotheses; curl zero alone is not sufficient on arbitrary domains.

**Coordinates and tensors:** retain volume and area Jacobians with correct domains (e.g. whether the polar angle is measured from the positive vertical axis), and distinguish ordinary component differentiation from basis derivatives in curvilinear coordinates. For tensor transformation rules, state the rotation convention, free and summed indices; an alternating pseudotensor acquires orientation sign under improper orthogonal transformations when that distinction is in scope.

**Boundary-value problems:** distinguish Dirichlet from Neumann; for $\Delta u=f$ with outward prescribed $\partial_nu=g$, compatibility is $\int_V f\,dV=\int_{\partial V}g\,dS$; under standard connectedness and uniqueness hypotheses, Neumann solutions are determined up to a constant. The condition follows directly from Gauss.

### 9.8 Dynamics and Relativity — invariant, frame, initial data

Put modelling hypotheses and coordinate/frame conventions alongside results. Preserve conservation laws, derivation mechanisms, equilibrium/stability conditions, orbital mechanics, rotating frames, collisions and special relativistic kinematics/dynamics as developed. Contrast exact equations with approximations. A Newtonian energy identity is valid only with its stated assumptions, not in every frame with any force.

**Editorial example — central forces.** For a particle of mass $m$ in a central conservative potential $V(r)$, conservation of the vector angular momentum makes nonradial motion planar. In the plane, $L=mr^2\dot\theta$; the energy is

$$E=\frac12 m\dot r^2+V_{\rm eff}(r),\qquad V_{\rm eff}=V(r)+\frac{L^2}{2mr^2}.$$

For given $E,L$, allowed radii satisfy $E\ge V_{\rm eff}$, and turning radii satisfy equality. A circular orbit at $r_0>0$ requires $V_{\rm eff}'(r_0)=0$ and the corresponding circular-orbit energy. At a nondegenerate minimum, a small radial perturbation has angular frequency $\sqrt{V_{\rm eff}''(r_0)/m}$; at a nondegenerate maximum, it is unstable; zero curvature requires further analysis. If using specific energy and angular momentum, divide consistently by $m$. This one entry gives the practical route from a potential plot to qualitative motion and a local frequency.

**Editorial example — rotating frames.** For a vector $A$, the inertial derivative satisfies $(dA/dt)_{\rm inertial}=(dA/dt)_{\rm rotating}+\Omega\times A$. Apply twice to position relative to the rotating origin to recover the Coriolis, centrifugal and Euler terms (plus origin acceleration for a translating origin). Include the full expression with sign conventions in the final reference, not merely the three effect names. Identify which side of Newton's equation the apparent forces occupy.

**Editorial example — relativity.** With $x^0=ct$ and signature $(+,-,-,-)$, preserve $s^2=c^2\Delta t^2-|\Delta\mathbf x|^2$, Lorentz transformations with the direction of the relative velocity, and the invariant $E^2-c^2|\mathbf p|^2=m^2c^4$. If the notebook uses a different signature, follow it coherently. Distinguish the proper time of a timelike worldline from coordinate time between general events. When solving collisions, conserve total four-momentum in one frame, use its invariant to identify centre-of-momentum energy, and check kinematic admissibility. Do not use massive-particle rest-frame formulas for lightlike particles. Keep the nonrelativistic limit as a useful independent check.

## 10. Cross-course connections, provenance and exceptions

A reference may point out a genuinely reusable mechanism across courses (e.g. matrices and linear systems in differential equations, eigenvalue stability in mechanics, vector calculus divergence theorems in dynamics). These pointers should be brief, located where useful, and do not justify importing an entire chapter from another course.

The permanent note is the evolving record of the learner's understanding. If a supplementary fact makes an important method work, confirm it from the current notebook and course scope; if it is not established there, label it as an additional fact or scope note. Never silently enlarge a course by combining all knowledge of a subject. Do not describe an illustrative example as a lecture example unless verified.

Use the same notation as the permanent notebook unless there's a compelling reason to standardise a formula inside the reference. If alternative notation is common (e.g. geometric support or rate/scale conventions), give the correspondence locally; do not switch halfway through. Preserve the distinction between exact equations and leading-order approximations. Use a scope label for missing hypotheses or a source inconsistency that the reader needs to know about. A source error should not be reproduced just for fidelity; verify it and distinguish any correction from the lecture's actual statement.

Default to concise source-page or section locators as appropriate to the existing format. Verify printed page numbers, not blindly PDF indices. Page locators should support navigation rather than clutter every display. Never invent a locator or cite a source you have not seen.

## 11. LaTeX, page design and navigation

### 11.1 Preserve the established reference family

The output is a standalone LaTeX course reference and its reading PDF, not another permanent chapter. In this repository the source lives under the outlines directory and the published PDF uses the outline suffix. Start with the current sibling reference whose structural demands are most similar; use its actual preamble, not an invented approximation of our permanent-note style.

The existing family uses a compact, legible A4 article layout, restrained typography, monochrome-friendly mathematical displays, clear running headers, a short contents page/navigation and consistent local topic headings. It is intentionally denser than the permanent notes but should still be comfortable to read and annotate on paper. Do not arbitrarily change geometry, fonts, margins or the common permanent-note preamble. If a better reference layout is warranted, test it on representative dense and sparse pages before adopting it, document the reason, and do not silently restyle unrelated references.

Typical local macros in the corpus include `\topic` (topic heading with source locator), `\term` (inline term), `\proofidea`, `\use`, `\eg`, `\warn`, and `\scope`; many use a `lookup` table environment or equivalent wrapping columns. Check each source's actual definition and argument signature before use. The labels are editorial roles, not obligations to populate all of them in every entry.

### 11.2 What gets visual emphasis

- Section headings: clear major mathematical divisions.
- Topic headings: question, theorem or method name directly findable from the contents or by skimming.
- Inline bold: definitions or meaningful branch names, not entire explanatory paragraphs.
- Display math: central statements, decisive identities, and compact derivations; use inline math for small symbols and routine expressions.
- Boxes: especially actionable results or conclusions. Use sparingly; if everything is boxed, nothing is prominent.
- Tables: comparisons or selection criteria, with concise column headings and wrapping text. A table is not a substitute for a necessary proof.
- Local warning or scope line: exact failure mode and remedy, not generic cautionary filler.

No color-only distinctions, decorative numbering, distracting panels or gratuitous labels. Do not enlarge whitespace merely to make a selected formula look impressive. Equally, do not squeeze type to hit an arbitrary page count. Aim for clear mathematical grouping and efficient reading.

### 11.3 Representative source structure

Adapt the following fragment to the actual local macro definitions and replace the placeholder locator with a verified one. It is not a full compilable standalone file.

```latex
\topic{Linear systems: existence and uniqueness}{[verified source locator]}

\term{Consistency} The system $Ax=b$ is soluble iff
$b\in\operatorname{im}A$.

\[
  \boxed{\{x:Ax=b\}=x_0+\ker A}
  \qquad(Ax_0=b).
\]

\proofidea
Subtract one solution: $A(x-x_0)=0$.

\use
Row-reduce the augmented matrix. Check inconsistency,
then take free variables as parameters.

\warn
A singular square matrix need not give an inconsistent system.
```

The boxed formula has a condition attached. The proof idea is a mathematical step, not "by linearity". The use line tells the reader what to do.

### 11.4 Pagination and typography

Use flexible alignment environments for wide calculations; break long displays at meaningful equality or implication signs. Avoid giant unbreakable blocks; for long tables use wrapping columns, split them by concept, or use the established long-table pattern where appropriate. Prefer `\Needspace` or the existing topic-spacing macro to manual page breaks everywhere. Do not strand a heading, tiny final table row, warning or single important formula at a page boundary.

Avoid unjustified negative spacing and local font reductions. Give a tall fraction or matrix enough vertical room. Insert a little whitespace between unrelated mathematical topics, not between every line of a single derivation. Tables must retain readable labels. Check that all page references and hyperlinks land correctly and that running header text fits.

Numerical page counts are a consequence of scope and readability. The eight Part IA references have different lengths because their content is different; do not standardise the page length at the expense of results.

## 12. The complete production and maintenance workflow

Follow this workflow for a whole-course rewrite. For a local correction use the same checks at proportionate scale.

1. **Identify the artifact.** Read AGENTS and both editorial handbook roles. Confirm course slug, current branch, exact source and published paths. A reference rewrite is not permission to alter the permanent notebook, example sheets, tracker or learning status.
2. **Fetch current sources.** Read the current reference if present, the complete current permanent notes and original lecture material. Pull/fetch or use the repository connector rather than relying on an old generated PDF. Inspect relevant workflow files and the actual build instructions. If important current source material is inaccessible, disclose that and avoid calling an incomplete draft comprehensive.
3. **Inventory.** For each permanent chapter, list results, definitions, conditions, exceptions, methods, proof mechanisms, substantive examples and source locators. Include end-of-course and short subsections. Mark what must appear and where. Compare with Naylor's scope to find omissions and supplement boundaries.
4. **Design information architecture.** Decide the major topics, their ordering and any front lookup table. Preserve conceptual dependencies, but make related applications findable. Use an existing reference's source as a typesetting baseline without inheriting its mathematical structure blindly.
5. **Write content.** Construct each mathematical entry using §§5–9. Write the theorem before its use; place decision rules next to formulas; retain essential calculations and arguments. Do not compress merely by summarising each paragraph of the full notes.
6. **Coverage pass.** Walk the inventory backwards, marking the exact location that covers each item. Scan the permanent notebook and lecture notes for all hypotheses, special cases, and terminal results. If two entries have been merged, ensure both needed functions survived.
7. **Mathematical pass.** Verify notation, signs, quantifiers, constants, domains, dimensions, branch conditions, examples, and proof logic. Inspect all formulas, not just the new ones. Cross-check critical identities by substitution, direct derivation or an independent small calculation where suitable.
8. **Operational pass.** Test representative problems and proof questions. Evaluate if the reader can identify the technique, choose the correct branch and proceed. Add only missing decisive information.
9. **Editorial pass.** Eliminate repeated statements, unnecessary narrative and labels; preserve mathematics. Check section order, title clarity, local source references, and consistency with siblings.
10. **Build and inspect.** Produce the actual reference PDF from the final source. Inspect the compiler log; render the final PDF and inspect every page, not just the source. Fix any overflow, missing glyph, orphaned heading, poor table layout or unreadable math, then recompile and re-inspect affected pages.
11. **Publish.** Update the correct repository source and published PDF; validate README links if they already refer to the reference. Keep unrelated changes and other build products out of the edit. Do not change course progress or claim the learner has completed new material.
12. **Report.** Give the exact changed paths or links, briefly summarise scope and notable editorial decisions, and disclose any missing or uncertain source, source correction, or build verification limitation.

### 12.1 Creating a new course reference

Create the inventory from scratch and pick the format baseline from the current corpus. Do not start from a generic internet cheat sheet. No existing outline is required. The absence of a local outline does not license omission of proofs, notation or conditions. Use the source structure and practice problem types to decide what to emphasise, not to exclude lesser-emphasised course results.

### 12.2 Thorough rewrite

Use the old outline only for comparison and preservation of useful additions. Audit faithfulness anew against permanent notes and lecture content. It is permissible to replace the information architecture entirely. Do not simply cosmetically reformat or paraphrase the old entry order; its omissions may be inherited. Preserve valid learner-specific nuances and mark any changed conventions when they matter.

### 12.3 Incremental update

Read the latest permanent chapter and the surrounding reference topics. Add the improved argument or result where it naturally belongs. Remove superseded versions; do not append repeated snippets indefinitely. Check cross-references, table rows, examples and nearby notation. Recompile and inspect the updated PDF. The reference should grow with learning while staying internally coherent, not accumulate chronological discussion fragments.

### 12.4 Local audit without a rewrite

List concrete mathematical and editorial defects, fix only the necessary source scope, and preserve intentional wording that remains correct. A request to audit the reference is not a request to change the entire permanent notebook or all course references. Distinguish "checked against the supplied sources" from "independently verified every proof".

## 13. Verification, publication and acceptance

### 13.1 Repository build and publication

Read the current [Makefile](Makefile) before building. At the time this handbook was written, standalone outlines are discovered from `outlines/*.tex`. The full `make outlines` target builds references and provides their convenience links in the local PDF area. The `make publish-pdfs` target builds and refreshes all published course PDFs, including `published/<course-slug>-outline.pdf`. Prefer an appropriately scoped build when changing only one reference; do not commit unrelated regenerated PDFs.

For example, with the correct slug substituted, the target-specific equivalent is to build the LaTeX source with latexmk and then publish its resulting PDF to the exact established destination:

```bash
slug=vector-calculus
latexmk -pdf -interaction=nonstopmode -halt-on-error \
  -file-line-error -synctex=1 -outdir=outlines/build \
  "outlines/$slug.tex"
cp "outlines/build/$slug.pdf" "published/$slug-outline.pdf"
```

Check current paths and tool availability first. Build from the repository root so relative paths match. A stale existing PDF is not evidence of a successful build. Use the repository's established toolchain if the command or layout changes. Check the actual diff and avoid committing temporary logs, aux files or generated scratch renders.

If the user explicitly requests an alternate deliverable (e.g. only the PDF for review), follow that instruction; do not manufacture a commit if unauthorized. If publishing to the shared repository, preserve intervening changes, use a normal scoped commit, and verify the updated branch and links.

### 13.2 Acceptance checklist

**Mathematics and scope**
- [ ] All course chapters reviewed against current permanent notes and original lecture source.
- [ ] Every substantive definition, result, case, classification and method retained or intentionally accounted for.
- [ ] Domain, field, regularity, sign and initial/boundary conditions correct.
- [ ] No unsupported extensions, invented citations or misleading claims of completion.
- [ ] Important argument mechanisms retained; examples independently checked.
- [ ] Similar-looking theorems distinguished, false converses not implied.
- [ ] Approximation statements and error conditions clear.

**Operational quality**
- [ ] Reader can identify the relevant method from problem data.
- [ ] Method steps include branch conditions and expected form of answer.
- [ ] Representative proof questions have reconstructible argument skeletons.
- [ ] Tables and summaries help retrieval, rather than duplicating or hiding detail.
- [ ] Examples are compact, distinctive and illuminating.
- [ ] No meaningful theorem is reduced to a mnemonic without assumptions.

**Editorial and visual quality**
- [ ] Topic hierarchy supports rapid lookup; contents matches actual structure.
- [ ] No unnecessary prose, repetitive explanations, empty roles or excess labels.
- [ ] Consistent mathematical notation and source labels.
- [ ] Final PDF builds from final source, opens and has been inspected page by page.
- [ ] No clipping, misleading breaks, unintended overfull boxes or illegible tables.
- [ ] Running headers, pagination and navigation sensible.

**Repository integrity**
- [ ] Current source and intended published PDF correspond.
- [ ] Only authorized files changed; preserved concurrent user edits.
- [ ] No unrelated tracker, permanent notes, template or build-artifact changes.
- [ ] Publication / commit verified if requested; limitations disclosed.

The checklist is a quality gate, not a claim that an agent has achieved it by printing the checklist. Report what was actually checked.

## 14. Reference corpus and calibration exercises

### 14.1 Read the actual Part IA corpus

Use these current sources and rendered PDFs as examples of our house style. Their purpose is calibration across mathematical subjects, not automatic mathematical authority for a new field. When starting a future course, compare at least a computation-heavy and a proof-heavy reference, plus the closest subject. Re-fetch the current versions.

| Course | LaTeX reference | Reading PDF | Calibrate against |
| --- | --- | --- | --- |
| Numbers and Sets | [Source](outlines/numbers-and-sets.tex) | [PDF](published/numbers-and-sets-outline.pdf) | Proof mechanisms, logical definitions, arithmetic procedures |
| Differential Equations | [Source](outlines/differential-equations.tex) | [PDF](published/differential-equations-outline.pdf) | Method dispatch, resonance, jumps, special cases |
| Vectors and Matrices | [Source](outlines/vectors-and-matrices.tex) | [PDF](published/vectors-and-matrices-outline.pdf) | Algebraic formulas plus geometric explanation |
| Groups | [Source](outlines/groups.tex) | [PDF](published/groups-outline.pdf) | Structural proof patterns and criteria |
| Analysis IA | [Source](outlines/analysis-ia.tex) | [PDF](published/analysis-ia-outline.pdf) | Quantifiers, compact proofs, theorem comparison |
| Probability IA | [Source](outlines/probability-ia.tex) | [PDF](published/probability-ia-outline.pdf) | Distribution tables and conditioning |
| Vector Calculus | [Source](outlines/vector-calculus.tex) | [PDF](published/vector-calculus-outline.pdf) | Integration elements, orientation, coordinate formulas |
| Dynamics and Relativity | [Source](outlines/dynamics-and-relativity.tex) | [PDF](published/dynamics-and-relativity-outline.pdf) | Invariants, physical regimes, stability, conventions |

Read the [Permanent Notes Editorial Handbook](PERMANENT_NOTES_GUIDE.md) for the source notebook's standard and [AGENTS](AGENTS.md) for overall workflow. Naylor's original lecture PDFs supplied to the project are the primary external scope check. Examples in this handbook are written as adapted editorial specimens rather than literal quotations or complete replacements for any current course entry.

### 14.2 Calibration exercises for a new agent

Before writing an unfamiliar subject, practice producing miniature entries. These are not exercises for the learner, but tests of the agent's judgement.

| Assignment | Minimum acceptable outcome | Common failure |
| --- | --- | --- |
| Compress a two-page proof of an existence result | Statement with hypotheses; explicit construction/approximation; reason it works; conclusion | Only theorem name or a vague citation |
| Compress three examples of a solution method with one exceptional case | General algorithm; decision rule for exception; one focused example | Delete the exception or preserve all arithmetic |
| Build a distribution table | Support, parameter conventions, mass/density, available moments/transform, modelling cue | Formula with undefined parameters |
| Record an integral theorem | Domain and regularity, orientation, exact identity, when to use, singularity warning | Formal equality without geometric data |
| Record an isomorphism theorem | Domain/codomain, kernel normal, image, well-defined map and why injective/surjective | Claim quotient is always entire codomain |
| Record a repeated-root method | Root criterion, multiplicity, basis or modified ansatz, verification | Treat a repeated root as two independent copies |
| Record a convergence test | Exact assumptions, decision limits, inconclusive branch, at least one counterexample where useful | Treat inconclusive as false |
| Record a physical approximation | Exact starting equation, approximation parameter, resulting relation, regime of validity | Present leading-order equation as exact |

For each entry, write the complete statement from source first. Then remove development that can be reconstructed routinely while preserving the decisive information. Compare with a sibling outline; if your entry is more verbose, identify the specific retained mathematical value. If shorter, demonstrate that the important mathematical result survives.

### 14.3 Final editorial question

Before publishing, imagine the learner has returned to the topic six months later and has only this document open. Can they find the appropriate result, check its assumptions, execute the method, and remember the central reason why it works? Is everything important in the permanent notebook represented without turning this artifact back into the permanent notebook?

If either answer is no, revise. A reference is successful not because it is short, but because it is **complete in essentials, economical in development, and useful in action**.
