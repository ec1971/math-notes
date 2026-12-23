# Writing permanent mathematical notes from Cambridge lectures

An editorial handbook for agents maintaining Jingchao Liu's mathematics notebook.

This is the authoritative editorial handbook for permanent notes, linked from [AGENTS.md](AGENTS.md) and the [README](README.md). It is primarily for converting Daniel Naylor's Cambridge lecture notes into durable, independently readable LaTeX chapters, and for maintaining those chapters as the learner studies. It codifies the practices developed in the eight Part IA subjects. It is not a substitute for reading the lecture or the current repository.

Read [writing-samples.md](writing-samples.md) and the actual [second-order linear ODE chapter](differential-equations/chapters/04-second-order-linear.tex) before writing. The approved passage is the primary stylistic calibration; this handbook governs the editorial workflow. The [exercise workflow](EXERCISE_WORKFLOW.md), [revision workflow](REVISION_WORKFLOW.md) and [proof anticipation](PROOF_ANTICIPATION.md) govern the corresponding learning activities, not permanent-note style. The examples below illustrate how to apply that standard; they are not mandatory templates or replacement course notes.

## Contents

1. [What we are making](#1-what-we-are-making)
2. [Sources, scope and preparation](#2-sources-scope-and-preparation)
3. [The end-to-end writing procedure](#3-the-end-to-end-writing-procedure)
4. [Choosing the right degree of detail](#4-choosing-the-right-degree-of-detail)
5. [Mathematical prose and structure](#5-mathematical-prose-and-structure)
6. [Definitions, statements and proofs](#6-definitions-statements-and-proofs)
7. [Derivations, calculations and worked examples](#7-derivations-calculations-and-worked-examples)
8. [Motivation, intuition, diagrams and classification](#8-motivation-intuition-diagrams-and-classification)
9. [Subject-specific calibration](#9-subject-specific-calibration)
10. [Editing existing notes without losing learning](#10-editing-existing-notes-without-losing-learning)
11. [LaTeX and page design](#11-latex-and-page-design)
12. [Verification, publication and acceptance](#12-verification-publication-and-acceptance)
13. [Reference chapters and calibration exercises](#13-reference-chapters-and-calibration-exercises)

## 1. What we are making

### 1.1 The purpose of the permanent notebook

The permanent notebook is a coherent mathematical reference that the learner can return to months later and reconstruct the mathematics from. It is written for an intelligent reader who knows the earlier prerequisites but may have forgotten the present argument. It should be sufficiently self-contained at that level to support learning, revision and problem solving. It should not require the original lecture, a recording, a chat transcript or knowledge of what question the learner asked yesterday to make sense.

Three objectives must be satisfied together:

- **Coverage:** preserve the essential mathematical content, structure, hypotheses, results, arguments and useful examples of the designated source and relevant existing personal notes.
- **Reconstructibility:** retain the steps that expose the nontrivial ideas and make the conclusions derivable again, rather than merely recognizable.
- **Economy:** express the mathematics with the fewest *unnecessary* words, repeated arguments and mechanical steps. Economy is not minimum length.

The canonical style is a carefully edited mathematics lecture note: connected prose, a deliberate order of ideas, precise notation, clear statements and proofs, and examples that illuminate the preceding theory. It has the mathematical precision of a good textbook without the digressions of a textbook intended for a much larger audience.

A useful mental test: can a mathematically mature but rusty reader reconstruct the decisive reasoning from the page alone? If not, it is too compressed. If the reader has to hunt through repeated motivation, procedural instructions or algebraic filler to find the decisive reasoning, it is too verbose.

### 1.2 Distinguish the artifacts

| Artifact | Purpose | Appropriate level of detail |
| --- | --- | --- |
| Lecture PDF (Naylor) | Primary course content and sequence | Source to understand, not layout to imitate |
| Interactive learning in chat | Resolve a particular uncertainty; develop independence | Incremental, adaptive, often expansive |
| Python notebook | Exploratory work, attempts, simulations, diagrams | May contain tentative, duplicated and unfinished material |
| Permanent LaTeX notebook / reading PDF | Durable synthesis of course knowledge and useful personal insights | Precise, economical, but retains mechanisms and proofs |
| Exam solution | Demonstrate a correct answer under exam conditions | Decisive steps and sufficient justification, often shorter than permanent notes |
| Operational reference / outline | Locate results, select methods, recall conditions | Compressed; may point to proofs in the permanent notebook |
| Reconstructed lecture manuscript | Recreate teaching and motivation when explicitly requested | Fuller narrative; separate from permanent notes |

Do not turn a course chapter into a cheat sheet or an exam-answer collection. Conversely, do not paste an interactive tutorial into the permanent notebook. An explanation that is valuable during the first encounter may need only a mathematical sentence or one intermediate equality in the finished chapter. Sometimes the whole explanation is valuable; preserve it when it exposes a difficult mechanism.

### 1.3 What fidelity means

Follow Naylor for the scope, principal order of concepts, hypotheses, notation, intended arguments, examples and the level appropriate to the course. Use our own chapter organization, statement environments, names and numbering. You may reorganize *within* a conceptual unit when this makes the logical dependencies clearer: state the result before proving it, collect repeated arguments, put an example immediately after its governing result, or move historical motivation into a remark. Do not rearrange an entire theory because another textbook happens to present it differently.

Fidelity does not mean copying sentences, blindly repeating an imprecise claim or reproducing every routine manipulation. It means the resulting notes teach the same mathematics, with justified improvements. The learner's established additions are part of the intended mathematics too. The current personal note, not the lecture, is the baseline for an explicitly requested style-only audit.

### 1.4 Non-negotiable editorial priorities

Correctness > preservation of mathematical substance and learner insights > coherent exposition > brevity > cosmetic polish.

- A valid proof must remain valid after compression.
- A theorem must not silently become more general or less precise.
- A new notation or definition must appear before its first meaningful use.
- An omitted detail must be genuinely reconstructible from prior material, not merely obvious to the writing agent.
- An example must perform mathematical work: illustrate a method, expose a condition, resolve a misleading intuition, or connect ideas.
- A useful diagram must reveal a relationship not as clear in prose alone.
- A chart of cases, formula box or summary cannot take the place of the derivation that explains it.
- Length, number of pages, number of headings and number of formulas are diagnostics, never targets.

## 2. Sources, scope and preparation

### 2.1 Read the current project before drafting

1. Retrieve the latest [AGENTS.md](AGENTS.md) from the live repository, not a remembered or attached older copy. Read this handbook and [writing-samples.md](writing-samples.md), including the referenced approved LaTeX chapter itself. Reading an agent's earlier summary of those files is insufficient.
2. Determine the task type and exact boundaries: fresh chapter, prepopulation, consolidation after study, source-alignment rewrite, style audit, targeted patch, or revision reference. Locate the requested chapter or section in the current subject's root document and chapter files. Inspect adjacent material, shared notation, labels, figures and the shared [preamble](preamble.tex).
3. Retrieve the actual source for the requested range. For Cambridge this usually means Naylor's lecture PDF in the project sources; verify the title, edition if relevant, printed page versus PDF page, section headings, and endpoints. Read the complete assigned range, including equations, figures, examples, remarks and the transition into the next topic. For a source-only style audit, read the existing notes instead; do not re-import Naylor contrary to the user's request.
4. Read the *current* personal chapter before doing anything destructive. Inspect the user's existing clarifications, derivations, annotations, cross-references and examples. Check what earlier sections have actually developed.
5. If a necessary source is missing or inaccessible, say what is missing. Do not reconstruct a page from the title, a generic syllabus or memory and then describe it as source-faithful. If only a source-independent audit is possible, make that limitation explicit.
6. If using supplementary notes, first identify the specific gap to resolve. Consult them selectively as permitted by AGENTS; do not merge two full presentations simply because both exist.

For generated notes, Naylor's text provides the spine. For personal-note revisions, the repository provides the spine. Explicit learner instructions override the default source choice.

### 2.2 Before writing, inventory the mathematics

Build a working inventory (in temporary notes, not automatically in the final chapter). For each concept, identify:

| Item | Questions to answer |
| --- | --- |
| Scope | What is being developed, and why here? |
| Definition | Exact data, domain, symbols and conditions? |
| Result | What does it say; equivalence or implication; existence, uniqueness or formula? |
| Proof | Which previous results are used, and what is the decisive idea? |
| Calculation | Which intermediate equations actually explain the method? |
| Conditions | Exceptional parameters, degenerate cases, orientation, regularity, field, convergence? |
| Example | What distinctive principle does it illustrate? |
| Remark | Does it explain applicability, interpretation or limitation? |
| Personal addition | What insight, proof variant or confusion-resolving explanation must survive? |
| Status | Proved, stated, heuristic, deferred, non-examinable, or unresolved? |
| Destination | Keep, merge, relocate, expand, compress, or omit with reason? |

The inventory is a coverage check, not a transcription plan. It prevents the common failure of rewriting only the easy or prominent results while losing the final examples, exceptional cases, intermediate lemmas or nontrivial proof details.

For example, a second-order constant-coefficient ODE unit has more than three solution formulas. It also contains the linearity/uniqueness structure, the substitution of an exponential, independence of the candidate solutions, the complex-root real basis, the repeated-root mechanism, and any meaningful resonance or detuning explanation. A chapter that prints three boxed formulas and a couple of examples has not necessarily covered the unit.

### 2.3 Resolve dependencies and notation

Map the concepts into a short dependency chain. For instance:

- Euclidean algorithm → Bézout → Euclid's lemma → unique factorization;
- subgroup and coset equality → coset partition → equal coset size → Lagrange;
- characteristic equation → eigenspaces → independence → eigenbasis → diagonalization;
- independence → generating functions of sums → branching recursion → fixed-point criterion;
- local derivative of a map → linearized area/volume scaling → change of variables.

Do not prove an earlier result using a later one unless explicitly announced as an alternative proof after the latter has been established. If a standard result is assumed in the lecture, say so when the dependence matters. Do not invent a missing proof and attribute it to the lecturer.

Settle notation at the unit level. Prefer the established notation in our current notes, especially if the learner has requested it. Translate the lecture consistently rather than mixing symbols halfway through. Preserve which quantities are exact and which approximate; distinguish vectors, scalars, matrices and operators; specify the field where it matters. Keep source hypotheses unless there is a verified reason to correct them.

### 2.4 Chunking substantial work

A large chapter should be handled in coherent conceptual units, not a fixed number of PDF pages. Read the whole assigned range for context first; draft and verify units in order. For multiple chapters, finish and audit each, then do a cross-chapter pass. Retain a coverage ledger until the entire scope has been checked. If time or access prevents completion, report exactly which units are finished rather than silently truncating.

Do not use one successful example as evidence that the rest of a chapter is good. Do not compare only word counts or section counts. Long chapters may deserve long notes; a short but conceptually dense chapter may require more space than the source.

## 3. The end-to-end writing procedure

### Step 1 — Understand before rewriting

Read each argument until you can explain in your own words what is being proved, why the method works, and how the conclusion follows. Re-derive important equations on scratch paper or in a notebook. In proof-heavy material, identify the exact uses of each hypothesis; in applied material, identify the physical assumption, modelling step, mathematical solution and interpretation separately.

A source equation that is difficult to follow is a signal to investigate. Do not hide it with “after rearranging” merely because the result is in the lecture. Conversely, once a line is understood, do not write a full account of your own scratch algebra if it teaches nothing.

### Step 2 — Construct a conceptual outline

Give each section a mathematical purpose. A typical development is:

- motivate the mathematical object, if not already evident;
- define it;
- establish structural properties or the governing theorem;
- prove or derive the result at appropriate depth;
- apply it in examples;
- add a limitation, comparison or insight if it serves a distinct purpose.

This is a flexible order, not a compulsory checklist. Sometimes an example motivates the definition, a short calculation precedes a theorem, or an intuitive observation suggests a proof. The important point is that the reader can see why the next object appears.

Do not make every stage a titled subsection. Use paragraphs, statement environments and short lead-ins for local structure. Use section headings only for genuine changes of topic.

### Step 3 — Write the mathematical skeleton

Write precise statements, definitions, key equations and proof structure before polishing sentences. Decide which equations deserve a display, which require aligned derivation, which cases need separate treatment, and what may be inline. Ensure the order is valid without relying on a later definition.

For a proof, outline the target and mechanism before writing details. For a derivation, list the starting equations, the operation that reduces the problem, the consequential intermediate formula and the resulting condition. For an example, list the initial data, choice of method, diagnostic steps and conclusion.

### Step 4 — Restore explanations at bottlenecks

Read the skeleton as someone who has not seen the lecture recently. At each consequential jump ask: what is the missing reason? Is it an earlier theorem, a change of variables, a rank condition, a cancellation, an independence assumption, a limiting argument, or an approximation?

Restore only what answers that question. Good additions are often a single sentence, a factorization, a matrix with visible columns, a short sequence of equalities, or the proof of a small lemma. For particularly unfamiliar arguments, a full paragraph or separate motivation is appropriate. See §4–9 for calibration.

### Step 5 — Integrate personal material

In an existing chapter, retain the learner's valid extra proofs, examples and illuminating explanations. Consolidate them into the natural location: a second proof after a proposition, a remark after a derivation, a special example after the general method. Do not append a transcript or maintain two near-identical versions.

If the user has not actually studied a prepopulated chapter, label it only as part of the prepared reference through the project's normal progress conventions. Never imply that a prewritten result is mastered, an exercise is completed, or an agent-generated insight is the learner's own.

### Step 6 — Edit for coherence and economy

Read the unit in sequence. Delete duplicated statements, redundant introductions and concluding paraphrases. Combine closely related examples where it improves comparison. Keep the logic in complete sentences, with equations performing the mathematics. Add a short transition when a section otherwise begins abruptly. Verify that definitions and conclusions agree with the actual derivations.

### Step 7 — Audit against sources and existing content

Return to the inventory. Check every essential item against the result. Mark where content was retained, relocated, strengthened, corrected, or intentionally omitted as redundant/routine. Revisit the original source for uncertain signs, ranges, hypotheses and final examples. If the source has an error, distinguish the corrected mathematical result from any uncertain reconstruction of the intended argument.

For an audit against existing notes only, use the old chapter as the inventory and compare before and after at the level of ideas, not lines.

### Step 8 — Verify the actual PDF and synchronize

Use the repository build/publication workflow in AGENTS. Read the compiled reading copy as a learner would; inspect the edited pages, not just the compiler exit status. Check relative links, equation/figure labels, chapter references and the contents page if affected. Commit and push source and required reading copies as instructed. Report what changed and what could not be verified. See §12.

## 4. Choosing the right degree of detail

### 4.1 The local decision rule

Do not set a universal proof length. Evaluate each step by its mathematical function. Keep an intermediate step when it does any of the following:

- introduces a new technique or contains the decisive trick;
- uses a hypothesis whose role is not evident;
- changes representation (basis, coordinates, frame, generating function, operator);
- is the first instance of a calculation that will recur throughout the course;
- establishes a nontrivial cancellation, vanishing, factorization or bound;
- explains why a proposed solution is sufficient, exhaustive, unique, stable, or independent;
- distinguishes two genuinely different cases, including an exceptional parameter;
- prevents a plausible but false inference;
- expresses an insight the learner previously found valuable.

Compress a step when the same technique has just been demonstrated, the algebra is a direct substitution or rearrangement, or the reader can reconstruct it immediately from the displayed premise and conclusion. Do not omit an essential argument simply because it is short enough to fit in an exam answer.

### 4.2 Calibration by scenario

| Scenario | Default treatment | Example |
| --- | --- | --- |
| Familiar definition | One precise sentence and formula | Kernel, subgroup, expectation |
| New abstract definition | Precise statement plus interpretation or one revealing example | Eigenspace, equivalence class, tensor transformation law |
| Elementary consequence | Inline proof or short paragraph | Every subgroup contains the identity |
| Structural theorem | Statement and complete proof with main mechanism visible | Cosets partition a group |
| Technically delicate proof | Name intermediate estimates and split stages when useful | Chain rule with zero increments; Riemann integrability |
| First general derivation | Show essential intermediate expressions and why the method is chosen | Repeated characteristic root; polar acceleration |
| Repetitive calculation | State method and show consequential simplification, then answer | Solving another routine quadratic characteristic equation |
| Exceptional/degenerate case | Separate exact conditions and outcome | Rotation through a multiple of $\pi$; repeated roots; deterministic branching |
| Long calculation | Use a few aligned displays interleaved with short explanations | Effective potential; recurrence coefficients |
| Geometric or physical interpretation | Formulate exactly, then add a sentence or well-labelled diagram | Rank and intersection of planes; rotating frames |
| Alternative proof | Keep if it teaches a different reusable idea or was requested | Bézout via least positive combination versus back substitution |
| Source states without proof | Clearly state its status; include proof only if authorized/useful and at course level | A general integral theorem |
| Non-examinable/deferred argument | Preserve the designation; keep useful idea without falsely making it a course prerequisite | Technical extension theorem |
| Personal clarification | Integrate the smallest complete resolution, not a transcript | Why $AP=PD$ |
| Routine example with no new feature | Combine with similar examples, abbreviate, or omit only if redundant and outside the user's preservation requirement | Several nearly identical integrations |

### 4.3 Three versions of the same argument

Consider the solution set of a consistent system $Ax=b$ for an $m\times n$ matrix over a field.

**Too compressed:** "The solutions are $x_0+\ker A$." This states the result, but conceals why the affine translation is exact and not merely a family of solutions.

**Too expansive:** "We take some solution that we will call x-zero. Now we want to understand what happens if we take a second solution. Remember that a matrix is linear. We can subtract them because the right-hand sides are equal. Therefore we obtain zero. So we can see that all solutions differ by a vector in the kernel. We also want to check the other direction..." This repeats the logic verbally instead of performing it.

**Preferred permanent-note version:**

> Suppose $Ax_0=b$. Then
> $$
> Ax=b\ \Longleftrightarrow\ A(x-x_0)=0
> \ \Longleftrightarrow\ x-x_0\in\ker A.
> $$
> Hence the solution set is $x_0+\ker A$, an affine subspace of dimension $n-\operatorname{rank}A$. If $\ker A=\{0\}$ the solution is unique; otherwise, over $\mathbb R$ or $\mathbb C$, there are infinitely many solutions.

The equivalences prove both inclusion directions; the rank-nullity consequence connects the theorem to computation. The final field condition avoids falsely claiming infinitely many solutions over finite fields. Put the geometric examples and consistency test after this result, not inside the proof.

Reference: [Determinants and inverses](vectors-and-matrices/chapters/05-determinants-and-inverses.tex).

### 4.4 Do not compress at the point of novelty

The amount of detail should adapt as the course develops. At the first use of the trial function $e^{\lambda x}$, explain that differentiation acts by scalar multiplication on it. In later examples, one may simply give the characteristic polynomial and its roots. At the first use of a Jacobian, explain the local linear map and its determinant; later coordinate integrals need only the map, domain and Jacobian. At the first use of a repeated-index contraction, show what is being contracted if the expression is nontrivial; do not repeatedly teach Einstein summation.

The same rule applies within a proof family. Prove the first assertion carefully. For a second assertion, "the same argument" is sufficient only if the replacement or correspondence is clear and valid. State the substitution or modification if the reader could otherwise be unsure. Do not repeat an entire argument verbatim unnecessarily, but do not abbreviate away a genuinely different step.

### 4.5 Depth versus length

A dense line of equations can be harder than two short paragraphs. A full proof may be only five lines if the mechanism is elementary. A single subtle calculation may need half a page. The goal is not to make every section equally long or uniformly sparse.

When comparing with Naylor, materially shorter notes prompt an audit, not automatic expansion. Did we omit results or reduce proofs to conclusions? Or did we remove duplicated explanations, external references and trivial worked algebra while preserving every mechanism? Likewise, materially longer notes prompt a duplication and relevance audit. They may be warranted by meaningful personal additions or fuller treatment of genuinely new mathematics.

## 5. Mathematical prose and structure

### 5.1 Write as finished mathematics, not instructions to a student

Use connected mathematical prose: "Let...", "Since...", "Thus...", "Conversely...", "It follows that...", "The remaining case is...". State what an argument does directly. Avoid narrating the agent's process, addressing the reader as a chat participant, or telling the reader to memorize something.

| Avoid | Prefer |
| --- | --- |
| "Now let's find out what happens next." | "To determine the fixed points, set $G(s)=s$." |
| "The following is an extremely important theorem." | State the theorem with a descriptive name. Importance becomes clear through use. |
| "We can basically think of it as..." | Give the exact mathematical interpretation or explicitly mark a heuristic. |
| "It is obvious that these vectors are independent." | Give the nonzero determinant or the decisive coefficient equation. |
| "After a lot of algebra, we get..." | Show the key simplification; compress only the routine remainder. |
| "What this tells us is that the two expressions are equal." | Use the equality as the conclusion. |
| "Remember from the previous lecture..." | "By rank-nullity, ..." or a precise local reference. |
| "The trick is to..." | "Write $y=uv$ so that ..."; give the reason. |
| "Key takeaway: The kernel is the set of vectors sent to zero." | Define the kernel once in the appropriate environment. |

There is no ban on "we": it is normal mathematical prose. Avoid repetitive conversational scaffolding, exaggerated importance, motivational coaching and artificial transitions. Avoid vague verbs ("handles", "deals with", "works") where the exact mathematical operation is available.

### 5.2 Paragraph-level architecture

A mathematical paragraph should normally make one move:

- explain the object or objective;
- carry out one argument;
- derive one relation;
- interpret one conclusion;
- distinguish a case.

A display equation belongs to the sentence or paragraph. Introduce it with the necessary context, and explain its consequence if nontrivial. Use punctuation around displays naturally. Do not stack unexplained equations or break every sentence into its own paragraph. Avoid a page-sized blob that combines theorem, proof, motivation and example with no visible separation.

For long passages, separate at logical boundaries, not every time an equation appears. Use a statement environment for the theorem, a proof environment for its proof, a remark for optional interpretation, and an example environment for application. Inside a proof, an ordered list is appropriate for two implications or genuinely separate claims. An aligned display is often preferable to a list of algebraic steps.

### 5.3 Headings, lists and numbering

- Use headings for mathematical concepts or substantial subtopics: "Orthogonal diagonalization", "Regular singular points", "Change of measure", not "Step 1", "What we need to know", or "Key takeaways".
- Do not create a subsection for each definition, proposition, tiny example, or proof step. Textbook-style statement environments already give structure.
- Use enumerated items for theorem parts, proof cases, alternative methods, and a collection of related examples. Preserve parallel grammar and matching levels of indentation.
- Use bullet lists or tables when the content is a genuine classification or a set of conditions. Do not convert a continuous proof into a list just because bullets look tidier.
- Use a brief labelled sentence for an important intermediate goal when a long proof has stages; do not manufacture a heading hierarchy.
- Maintain our own numbering. Lecturer statement/example numbers are not title prefixes. Example sheet and exam question identifiers are a different matter: retain their actual source numbering.

### 5.4 Placement and integration

Prefer results close to the definitions they need. Place a method's first example after the method, unless it deliberately motivates it. Place a counterexample immediately after the false converse or hypothesis it explains. Put interpretation after the precise formula unless it is necessary motivation to understand why it is introduced.

A proof of a result, its alternate proof and a worked application have distinct roles. Do not merge all three into one dense paragraph. Do not put an example between the statement and its proof unless explicitly justified. Avoid recapitulating the entire definition at the start of every example.

## 6. Definitions, statements and proofs

### 6.1 Definitions: supply the data and the condition

A definition should answer "of what?", "under what assumptions?" and "what exactly qualifies?". A short interpretation may follow, but is not a substitute.

**Insufficient:** "A coset is just a shifted subgroup."

**Preferred:**

> Let $H\leq G$ and $a\in G$. The left coset of $H$ represented by $a$ is
> $$
> aH=\{ah:h\in H\}.
> $$
> Similarly, the right coset is $Ha=\{ha:h\in H\}$.
> Left multiplication by $a$ gives a bijection $H\to aH$; in particular, if $H$ is finite then $|aH|=|H|$.

The last fact can be promoted to a lemma with proof if it is needed independently. Do not imply that $aH$ is a subgroup, or that the left and right cosets necessarily coincide.

**Another example:** define an eigenspace as $\ker(A-\lambda I)$; it contains zero even though an eigenvector must be nonzero. Explicitly distinguish these notions once, because later dimension arguments require the distinction.

### 6.2 State results so they can be used later

A theorem statement should be usable in isolation. Include the objects, space, hypotheses, quantifiers and conclusion; distinguish equivalence from implication. Put known terminology into a descriptive optional title only if the repository environment supports it. State "for every" and "there exists" where the distinction affects the mathematics.

For example, replacing "continuous functions are integrable" with "Every real-valued continuous function on a compact interval $[a,b]$ is Riemann integrable" preserves a crucial compactness condition. For change of variables, do not write "substitute and multiply by the Jacobian" without relevant assumptions on the map and region. For a probabilistic identity, state whether independence or a moment existence condition is required.

Include edge cases that affect applicability. Do not add every theoretical generalization you know. A note about finite groups does not need cardinal arithmetic; the course-level assumption is the point.

### 6.3 Proof architecture

A finished proof has a target, a mechanism, the necessary execution, and a conclusion.

1. Identify a starting fact or construction which leads to the target. Do not begin with an unrelated identity.
2. Show the decisive inference. If a hypothesis is used, make the use legible.
3. Handle further directions or cases where necessary.
4. End at the exact conclusion. A final "as required" is unnecessary if the conclusion is already explicit.

Use a separate lemma if an argument will be reused, is logically independent, or interrupts the main proof. Do not create a lemma for a one-line observation just to make the document seem more formal.

### 6.4 Example: a complete but economical two-stage proof

A common bad compression in the coset chapter is "cosets are equal or disjoint by closure." This does not give the mechanism. A common over-expansion proves the full same calculation separately for four choices of representatives. The following is sufficient and reusable.

~~~latex
\begin{prop}
    Two left cosets of a subgroup $H \leq G$ are either equal or disjoint.
\end{prop}
\begin{proof}
    First observe that if $c \in aH$, then $cH = aH$.
    Indeed, $c=ah_1$ for some $h_1\in H$, so for every $h\in H$,
    \[
        ch=a(h_1h)\in aH.
    \]
    Thus $cH\subseteq aH$. Conversely, $a=ch_1^{-1}\in cH$,
    and the same argument gives $aH\subseteq cH$.

    Now if $aH\cap bH\ne\varnothing$, choose $c$ in the
    intersection. Then $aH=cH=bH$.
\end{proof}
~~~

The first part establishes a useful local fact, and the second part uses it without repeating it. Closure and inversion both matter. Follow with the fact that $g\in gH$ because $e\in H$; hence the cosets partition $G$. To prove Lagrange one also needs equal cardinality via the bijection $h\mapsto ah$; do not jump from partition alone to divisibility.

Reference: [Cosets and Lagrange](groups/chapters/03-cosets-and-lagrange.tex).

### 6.5 Example: when splitting two assertions is essential

Suppose $v_1,\ldots,v_k$ are nonzero eigenvectors associated with distinct eigenvalues $\lambda_1,\ldots,\lambda_k$. The linear independence result can be proved inductively. Assume $\sum_i a_iv_i=0$. Apply $A-\lambda_k I$ to obtain
$$
\sum_{i=1}^{k-1} a_i(\lambda_i-\lambda_k)v_i=0.
$$
By the induction hypothesis and distinctness, $a_1=\cdots=a_{k-1}=0$; then $a_kv_k=0$ gives $a_k=0$. Begin the induction with one nonzero vector.

Now consider several independent vectors within each eigenspace $E_{\lambda_i}$. The conclusion that their union is independent is not literally the first statement (some eigenvalues are repeated). Group a proposed linear relation as $\sum_i w_i=0$, where $w_i\in E_{\lambda_i}$ is the combination from block $i$. If any $w_i$ is nonzero, the nonzero $w_i$ are eigenvectors for distinct eigenvalues and the first result contradicts their dependence. Hence all $w_i=0$, and independence within each block makes every coefficient zero.

This deserves a separate part of the proposition. The first proof can be used in the second rather than repeated; the new step is grouping by eigenspace. Do not compress both into "distinct eigenvalues give independent eigenvectors" or incorrectly apply the first result directly to the individual vectors in the second assertion.

Reference: [Eigenvalues and eigenvectors](vectors-and-matrices/chapters/06-eigenvalues-and-eigenvectors.tex).

### 6.6 Exact hypotheses at delicate steps

For analytical proofs, expose the point at which the tempting shortcut is invalid. For example, proving the chain rule by writing the difference quotient as a product containing
$$
\frac{g(f(x+h))-g(f(x))}{f(x+h)-f(x)}
$$
can fail when $f(x+h)=f(x)$. Instead set $k=f(x+h)-f(x)$ and write the differentiability expansions
$$
k=f'(x)h+h\alpha(h),\qquad
g(f(x)+k)-g(f(x))=g'(f(x))k+k\beta(k),
$$
where $\alpha(h)\to0$, $\beta(k)\to0$ and the errors may be defined as zero at zero. Since $f$ is continuous at $x$, $k\to0$. For $h\ne0$ division by $h$ gives
$$
\frac{g(f(x+h))-g(f(x))}{h}
=(g'(f(x))+\beta(k))(f'(x)+\alpha(h))
\longrightarrow g'(f(x))f'(x).
$$
This is still concise, but it makes the zero-increment case and the continuity use visible. A derivative formula alone or an unjustified product of quotients is not an adequate proof.

Reference: [Differentiability](analysis-ia/chapters/03-differentiability.tex).

### 6.7 Proofs not supplied by the lecture

Distinguish these cases:

- The source gives a proof but skips a locally reconstructible step: restore the step.
- The source gives a proof with a gap: find and justify a valid repair or mark the gap; do not hide it.
- The source intentionally states a theorem without proof: keep that status. Give an explanation/outline only when useful and label it accurately.
- The source gives a heuristic derivation: retain the heuristic's value but do not present it as a rigorous theorem proof.
- A new alternative proof is introduced by the learner or supplement: preserve it if genuinely useful; indicate distinct provenance where warranted.
- The argument remains unresolved: use the repository's todo convention; do not assert the missing result as established.

A diagram, numerical calculation or typical example can illustrate a theorem, not establish its universal truth. A proof by checking cases must actually exhaust cases. An approximate model is not an exact identity.

## 7. Derivations, calculations and worked examples

### 7.1 General derivation versus application

A derivation establishes a general method or formula and should expose why the method works. An application assumes that method has already been established, and demonstrates its use without re-proving it. Do not use a single numerical example in place of the general argument. Conversely, do not repeat the derivation for every numerical example.

A good derivation identifies:

- the governing mathematical equation, objects and assumptions;
- the reason for the chosen substitution or representation;
- the essential intermediate result that simplifies the problem;
- the condition under which the transformation is valid;
- the final solution, including missing cases or restrictions;
- the reason the solution is exhaustive or admissible, if that is claimed.

A good worked application identifies the data, the choice of method (if not evident), its key intermediate steps, and the exact final answer. If an example is designed to teach a particular technique, spend its space demonstrating that technique, not re-explaining everything else.

### 7.2 The primary calibration: second-order linear equations

Read the actual [approved chapter](differential-equations/chapters/04-second-order-linear.tex) before imitating this section. It balances structural mathematics, visible derivations, routine examples and deeper optional motivation.

For $L=aD^2+bD+cI$, $a\ne0$, the essential point of the exponential ansatz is
$$
D e^{\lambda x}=\lambda e^{\lambda x},
\qquad
L[e^{\lambda x}]=P(\lambda)e^{\lambda x},
\qquad P(t)=at^2+bt+c.
$$
Thus exponential solutions correspond to roots of the characteristic polynomial. Establish the two-dimensional solution space of the homogeneous equation using existence and uniqueness for prescribed initial data (under the relevant hypotheses) and linearity. This is why two independent solutions exhaust the solution space, not merely why their linear combinations are solutions.

For distinct real roots, the candidates are $e^{\lambda_1x}$ and $e^{\lambda_2x}$. Their ratio is nonconstant on a nontrivial interval, so they are independent. For a conjugate pair $\alpha\pm i\beta$, $\beta\ne0$, use the reality of the coefficients to extract real and imaginary parts, giving $e^{\alpha x}\cos\beta x$ and $e^{\alpha x}\sin\beta x$. Their independence follows from that of sine and cosine. State the real general solution in each case.

**Too compressed repeated-root derivation:** "If $\lambda$ is a repeated root, multiply the exponential by $x$." This is a useful recall formula but fails to teach why the multiplication works.

**Too verbose:** differentiate each term in prose, expand every product separately, then repeat the characteristic equation and conclude several times. Or give three different advanced proofs before the elementary one.

**Preferred permanent-note treatment:**

~~~latex
\begin{prop}
    If $\lambda$ is a repeated root of $P(t)=at^2+bt+c$,
    the general solution of $ay''+by'+cy=0$ is
    \[
        y=(A+Bx)e^{\lambda x}.
    \]
\end{prop}
\begin{proof}
    Seek a second solution of the form $y=xe^{\lambda x}$. Then
    \[
        y'=(1+\lambda x)e^{\lambda x},\qquad
        y''=(2\lambda+\lambda^2x)e^{\lambda x}.
    \]
    Hence
    \begin{align*}
        ay''+by'+cy
          &=\bigl[(2a\lambda+b)
               +(a\lambda^2+b\lambda+c)x\bigr]e^{\lambda x}\\
          &=\bigl[P'(\lambda)+xP(\lambda)\bigr]e^{\lambda x}=0,
    \end{align*}
    since a repeated root satisfies $P(\lambda)=P'(\lambda)=0$.
    The two solutions $e^{\lambda x}$ and $xe^{\lambda x}$
    are independent (their ratio is not constant), so they span
    the two-dimensional solution space.
\end{proof}
~~~

This is intended in the preceding constant-coefficient setting on a nontrivial interval. The key retained intermediate line exposes the derivative of the characteristic polynomial. The final line addresses completeness, which a substitution alone never proves.

An optional separate motivation is the coalescence of two roots. If $\lambda$ and $\lambda+\varepsilon$ approach each other, the normalized difference
$$
\frac{e^{(\lambda+\varepsilon)x}-e^{\lambda x}}{\varepsilon}
\longrightarrow xe^{\lambda x}.
$$
This explains where the second function comes from. It does not replace the actual proof for the repeated-root equation. If deriving detuning limits with coefficients depending on $\varepsilon$, check the dependence before discarding error terms. The approved chapter's longer discussion is an example of worthwhile explanatory detail, not licence to add optional extensions to every formula.

After the general derivation, a routine example is short:

> For $y''-4y'+4y=0$, $P(t)=(t-2)^2$, hence $y=(A+Bx)e^{2x}$.

If initial conditions are supplied, solve for the constants and give the resulting solution. Do not invent conditions to bulk up an example.

### 7.3 Show the algebra that explains the method

When a lecture goes from several expressions to a non-obvious identity, expose the grouping that makes the identity natural.

For a difference operator $L$ with constant coefficients and shifts, define $P(k)$ by $L[k^n]=k^nP(k)$. Because $L$ acts on the index $n$, and its coefficients are independent of $k$, it commutes with differentiation in the parameter $k$. Thus
$$
L[nk^n]
=L\!\left[k\frac{d}{dk}k^n\right]
=k\frac{d}{dk}\bigl(k^nP(k)\bigr)
=k^n\bigl(nP(k)+kP'(k)\bigr).
$$
At a nonzero root of $P$, the $nP(k)$ term vanishes; at a repeated root, $P'(k)$ also vanishes. This exposes why the coefficients are $P(k)$ and $P'(k)$ rather than unrelated expressions. State the indexing convention and nonzero $k$ condition appropriate to the recurrence. The operator is linear and independent of $k$; this, not an unexplained rule about shifting, is the reason the derivative passes through.

A later exercise applying the formula may simply refer back to it and compute $P(k)$ and its derivative. Reference: [Higher-order and discrete equations](differential-equations/chapters/05-higher-order-discrete.tex).

### 7.4 Series solutions: organize by mathematical dependency

A common failure is a page of substitutions, root conditions, recurrence relations, discussion of convergence, and repeated-root qualifications all in one paragraph. Split them by their actual function. For Frobenius at a regular singular point (using a right-hand interval $x>0$ for definiteness), write the equation in the form
$$
x^2y''+xp(x)y'+q(x)y=0,
\qquad p(x)=\sum_{j\ge0}p_jx^j,\quad q(x)=\sum_{j\ge0}q_jx^j.
$$
State the relevant analyticity assumptions and seek $y=x^r\sum_{n\ge0}a_nx^n$, $a_0\ne0$. Then the coefficient of $x^{r}$ gives the indicial equation
$$
I(r)=r(r-1)+p_0r+q_0=0.
$$
After displaying the reindexed coefficient relation, for $n\ge1$,
$$
I(r+n)a_n=-\sum_{j=1}^n\bigl[p_j(r+n-j)+q_j\bigr]a_{n-j}.
$$
Explain that one can solve successively as long as the coefficient on $a_n$ is nonzero. This denominator is the reason to discuss root separation; do not merely list possible forms for the second solution without relating them to the recurrence. Distinguish formal series manipulation, conditions for convergence, and which conclusions the course establishes or states.

The full treatment should then separately cover the two-root structure, exceptional integer difference, repeated root, any logarithmic second solution and relevant examples, according to the source. Do not claim a second log term must be nonzero in every integer-difference case. Do not silently assume the recurrence can be divided by zero. A compact comparison table can follow the derivation but cannot replace it.

Reference: [Series solutions](differential-equations/chapters/06-series-solutions.tex).

### 7.5 Matrix calculations: make structure visible

For diagonalization, the key fact is not just $P^{-1}AP=D$ but why the columns of $P$ are eigenvectors. If $P=(v_1\ \cdots\ v_n)$ and $D=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$, display
$$
AP=\begin{pmatrix}|&&|\\Av_1&\cdots&Av_n\\|&&|\end{pmatrix},
\qquad
PD=\begin{pmatrix}|&&|\\\lambda_1v_1&\cdots&\lambda_nv_n\\|&&|\end{pmatrix}.
$$
The two are equal exactly when $Av_i=\lambda_iv_i$ for every column. Thus $P^{-1}AP=D$ holds when these vectors form a basis. Conversely, if $P$ is invertible and the displayed similarity holds, the column equations follow, and the columns of $P$ form an eigenbasis.

This is superior to "immediately $AP=PD$": the matrix illustration does the explanatory work, and a sentence states the equivalence. Avoid an additional page of coordinate multiplication unless the learner explicitly needs it.

In a worked example show the characteristic polynomial, factorization, eigenvalues, the systems $(A-\lambda I)v=0$, the resulting eigenspaces, and the chosen basis. If an eigenvalue is repeated, show how its eigenspace dimension is obtained, and whether enough independent eigenvectors exist. For an orthogonal diagonalization show the basis choices, any necessary Gram–Schmidt step, normalization, and the resulting $P,D$. Do not omit normalization when concluding $P^{-1}=P^T$. Do not perform unnecessary row reductions when the solution space is evident from the displayed equations.

Reference: [Eigenvalues and eigenvectors](vectors-and-matrices/chapters/06-eigenvalues-and-eigenvectors.tex).

### 7.6 First-method examples versus routine examples

Consider the Euclidean algorithm. In the first general discussion, prove the invariant
$$
a=qb+r\quad\Longrightarrow\quad
\{d>0:d\mid a,\ d\mid b\}=\{d>0:d\mid b,\ d\mid r\}.
$$
The forward direction uses $r=a-qb$; the reverse uses $a=qb+r$. Explain termination by strictly decreasing nonnegative remainders. Then the last nonzero remainder is the gcd. This is the mathematical reason for the algorithm, not a mere recipe.

For a worked example, preserve the Euclidean chain:
$$
372=2(162)+48,\quad
162=3(48)+18,\quad
48=2(18)+12,\quad
18=12+6,\quad 12=2(6).
$$
Hence $\gcd(372,162)=6$. If the purpose is Bézout, back-substitute:
$$
6=18-12=3(18)-48
=3(162)-10(48)=23(162)-10(372).
$$
These lines are useful because they demonstrate how to construct the coefficients. There is no need to restate the invariant after every division. For a second gcd exercise that teaches nothing beyond the first, compress the calculation or combine examples.

Reference: [Elementary number theory](numbers-and-sets/chapters/02-elementary-number-theory.tex).

### 7.7 Cases, completeness and verification in examples

Whenever possible, the final output of a worked example should answer the actual mathematical question rather than merely present an intermediate value.

- A system of equations: characterize all solutions, including parameters or inconsistency; do not give only one particular solution.
- An eigenproblem: eigenspaces, not just roots of the characteristic polynomial. If asked for diagonalization, give the relevant matrices and conditions.
- A group example: demonstrate closure, identities, inverses or generation as required, not just plausible cardinality.
- An ODE: distinguish general, particular, and complementary solutions; apply all given conditions and check domain.
- A probability calculation: identify event or random variable, support, normalization and assumptions; do not give an unexplained decimal.
- A vector integral: state orientation/domain and include necessary Jacobian or boundary factors.
- A physical problem: distinguish units and sign conventions, check the physical range and limiting cases.

Do not add arbitrary "Step 1/2/3" headings to simple examples. If an example is genuinely multi-stage, short descriptive parts ("Eigenvalues", "Eigenspaces", "Orthogonal basis") can make it readable. Keep the method's mathematical flow primary.

## 8. Motivation, intuition, diagrams and classification

### 8.1 Motivation must perform a job

Retain motivation when it explains why a definition is introduced, why a method is chosen, what a result means, or how two ideas are connected. Remove generic encouragement and repeated descriptions of an already obvious purpose.

For example, in central force motion, the introduction of the effective potential is motivated by reducing the radial motion to a one-dimensional energy equation after angular momentum conservation. This makes the term purposeful rather than magical. In probability, generating functions encode a distribution and turn convolution of independent sums into multiplication. In linear algebra, an eigenbasis makes a linear map act independently on coordinates. These are concise mechanisms, not slogans.

Separate an optional intuition from a rigorous proof if putting it inside would interrupt the proof. Use a remark with an explicit status. A formal limit, physical picture or first-order approximation may suggest a result but is not a substitute for showing it under the stated assumptions.

### 8.2 Geometric explanations: represent the relationship

Use diagrams for geometry, coordinate changes, reflections, rotations, planes, vector fields, phase portraits, probability trees, force diagrams or spacetime events where the relationship is genuinely clearer visually. The diagram must encode the mathematical conditions. A generic picture of an object is not enough.

For linear systems in three variables, classification by rank and consistency is primary. Geometric illustrations may then show three planes meeting in a point, sharing a line, coinciding, or having no common intersection (including the configuration of two parallel planes cut by the third in two parallel lines). Limit each picture to the case claimed. Parallel lines of intersection do not imply a common line. Do not infer compatibility from rank of the coefficient matrix alone: the augmented rank matters.

For an illustrative table, over $\mathbb R$, assuming each row describes a genuine plane:

| Conditions | Common intersection |
| --- | --- |
| $\operatorname{rank}A=\operatorname{rank}(A\mid b)=3$ | One point |
| Both ranks $2$ | One line |
| Both ranks $1$ | One plane |
| $\operatorname{rank}A<\operatorname{rank}(A\mid b)$ | Empty |

Identical ranks provide the affine dimension; if rank zero is permitted in the algebraic system, the consistent case is all of $\mathbb R^3$, but zero rows are not genuine plane equations. Keep that distinction if treating general systems.

### 8.3 Transformations, approximations and signs in diagrams

For a coordinate change, show both parameter and physical domains when helpful. Mark correspondence of boundary curves and excluded or collapsed parts, orientation when relevant, parameter range and singularity. A polar coordinate rectangle maps to an annular sector (subject to range); the $r=0$ edge collapses; the angular seam needs consistent treatment. A local linearization diagram explains the determinant as an area or volume scaling, but the integral theorem requires its own hypotheses.

For a vector field or physical diagram, mark direction of relevant vectors and axes, not only magnitude. In rotating frames, distinguish inertial and rotating observations; in special relativity, distinguish events, worldlines and frame-dependent simultaneity. Use consistent letters with the surrounding note.

Drawings should remain legible in the monochrome reading PDF and at normal printed size. Label variables close to the relevant object, avoid relying on colour alone, and remove decoration. If a diagram adds no information beyond a single equation, do not create one just to make the chapter longer.

### 8.4 Classification tables and formula boxes

A table is effective when values in several cases share meaningful axes (conditions, formula, geometric interpretation, solution count). Use it to compare, not to hide different hypotheses. Write the theory before the table if the table depends on the derivation. Keep a table narrow enough for the printed page; split complex cases into prose if needed.

Box a result only when it has lasting navigational or operational value: a central formula, a useful final solution, a major classification or strategy. The shared statement environments already identify important results. Do not box every intermediate line. Prefer the existing restrained black/white mathematical styles, not coloured callout cards or decorative badges. The box must not detach the formula from its conditions.

## 9. Subject-specific calibration

The principles above apply uniformly, but the location of mathematical difficulty differs across subjects. Use the following examples to calibrate the level of detail, not as a substitute for reading each source. All chapter links refer to the personal repository; the illustrations are compact editorial reconstructions, not quotations or exact representations of Naylor's wording.

### 9.1 Analysis IA: the proof is the content

In Analysis a theorem without its argument often loses the central lesson. Preserve quantifiers, domain, order of limits and choice of bounds. Do not replace a precise limit proof by intuitive language. On the other hand, do not unpack the definition of a limit anew in every line once it is known.

**Scenario: monotone functions are Riemann integrable.**

Too short: "Upper and lower sums approach the same integral as the partition gets fine."

Preferred: Let $f:[a,b]\to\mathbb R$ be increasing and $a<b$. Take the uniform partition $x_i=a+i(b-a)/n$. Then
$$
\begin{aligned}
U(f,P)-L(f,P)
&=\frac{b-a}{n}\sum_{i=1}^{n}(f(x_i)-f(x_{i-1}))\\
&=\frac{b-a}{n}(f(b)-f(a))\longrightarrow0.
\end{aligned}
$$
By the upper/lower sum criterion, $f$ is Riemann integrable. The decreasing case follows by applying the result to $-f$.

Keep the telescoping display: it is the mechanism. There is no need to list the intervals separately or give a separate formal proof of the limit of a constant times $1/n$. For the continuous-function theorem, the relevant mechanism is different: uniform continuity on the compact interval, with an oscillation bound chosen so the sum of errors is less than the desired tolerance. Do not simply substitute continuity for monotonicity in the preceding argument.

**Scenario: convergence.** For a proof that a sequence converges, distinguish a guess for the limit from the proof. For a recursive sequence, a fixed-point equation identifies possible limits *provided the limit exists*. A monotonicity/boundedness argument may establish existence before the fixed-point equation determines it. Check the sign of denominators, initial term and induction step. A counterexample to a converse should satisfy the full asserted premises and violate exactly the proposed conclusion.

Read [Limits and convergence](analysis-ia/chapters/01-limits-and-convergence.tex), [Differentiability](analysis-ia/chapters/03-differentiability.tex), and [Integration](analysis-ia/chapters/05-integration.tex). Use the chapter-specific notation. The separate textbook-based Analysis conventions in AGENTS remain applicable to those textbook notes, not lecturer numbering in Cambridge chapters.

### 9.2 Numbers and Sets: discrete logic, constructions and counterexamples

Preserve both directions of divisibility and equivalence statements. Do not treat a constructed integer, rational or set as valid without checking membership, well-definedness or the required property. Avoid circular use of later results (e.g., proving Euclid's lemma by invoking unique factorization when it is needed to establish unique factorization).

**Scenario: uniqueness of a CRT solution.** If $m,n$ are positive coprime integers, and $x,y$ satisfy the same residues modulo $m$ and modulo $n$, then both $m$ and $n$ divide $x-y$. Coprimality (via Bézout or the preceding divisibility lemma) implies $mn\mid x-y$. Thus the solution is unique modulo $mn$, not as an integer. For existence choose $u,v$ with $um+vn=1$ and verify the constructed candidate
$$
x=a\,vn+b\,um
$$
has residues $a$ modulo $m$ and $b$ modulo $n$. This verification can be a pair of displayed congruences; the candidate itself should not appear unexplained. Its coefficients act like switches, equal to $1$ modulo one modulus and $0$ modulo the other.

**Scenario: relations and quotient constructions.** State the underlying set and prove reflexivity, symmetry and transitivity where required. If defining an operation on equivalence classes, prove independence from representative before appealing to the new operation. Distinguish the class from its elements. A diagram of a partition is useful intuition but not proof that equivalence classes partition the set.

**Scenario: long existence or impossibility proofs.** For an irrationality or transcendence argument, expose the two competing estimates, the nonzero condition underlying any integer lower bound, and the final contradiction. Do not bury the key inequality in a long decimal calculation. A useful proof may need an intermediate lemma, then an application showing why the chosen approximations violate that lemma.

Read [Elementary number theory](numbers-and-sets/chapters/02-elementary-number-theory.tex) and [Real numbers](numbers-and-sets/chapters/03-real-numbers.tex).

### 9.3 Groups: prove structure, not just assert the familiar picture

Specify the ambient group, operation and type of object. In constructions involving permutations or geometric symmetries, state composition convention when it affects formulas. Separate existence, normal form, distinctness and completeness. Group axioms should either be shown or inherited by a justified subgroup argument.

**Scenario: dihedral group.** If $r$ is a rotation by $2\pi/n$ and $s$ a reflection of a regular $n$-gon ($n\ge3$), the relation $srs=r^{-1}$ implies $sr^k=r^{-k}s$. It reduces words in $r,s$ to $r^k$ or $r^ks$. But a word reduction alone does not prove these are *all* polygon symmetries: show every symmetry sends a fixed vertex to one of $n$ vertices, and sends a fixed adjacent vertex to one of its two neighbours; those images determine the symmetry (using the appropriate geometric lemma). Thus there are at most $2n$. Show the $2n$ proposed symmetries are distinct, e.g. orientation distinguishes rotations from reflections and cancelling the common $s$ reduces the latter comparison to rotations. This proves the claimed order and exhaustive description.

A weak note lists $r^n=s^2=e$ and $srs=r^{-1}$ and announces the group order. An excessively long note checks every multiplication pair individually when the normal form and subgroup construction already suffice. The preferred approach uses the relations for reduction and the geometric argument for existence/exhaustiveness; explain whichever part is new.

**Scenario: homomorphisms and quotient groups.** Specify domain and codomain; prove the homomorphism identity; obtain kernel/image properties by the relevant theorem or argument. For the quotient operation, normality is what lets representatives change consistently. Do not state a quotient group for an arbitrary subgroup. Preserve the distinction between the set of cosets and a group structure on that set.

Read [Dihedral and symmetric groups](groups/chapters/02-dihedral-and-symmetric.tex) and [Cosets and Lagrange](groups/chapters/03-cosets-and-lagrange.tex).

### 9.4 Vectors and Matrices: combine algebra and geometry without conflation

State dimensions, field and basis convention; show the column/row structure when that is the point. Include matrix calculations in readable aligned layouts. Explain transformations as linear maps rather than merely symbol manipulation.

**Scenario: eigenvalues of a planar rotation.** For
$$
R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta\end{pmatrix},
$$
the characteristic polynomial (using $\det(tI-R_\theta)$) is
$$
t^2-2t\cos\theta+1=(t-e^{i\theta})(t-e^{-i\theta}).
$$
Over $\mathbb C$, $(1,-i)^T$ is an eigenvector for $e^{i\theta}$ and $(1,i)^T$ for $e^{-i\theta}$ (show the eigensystem or a direct multiplication at first encounter). For $\sin\theta\ne0$, no real eigenvalue or nonzero real eigenvector exists; over $\mathbb C$ the eigenvalues are distinct. When $\theta$ is a multiple of $\pi$, the matrix is $\pm I$, so every nonzero real vector is an eigenvector. This is the mathematical content that the example illustrates: the ground field matters. Do not simply state "a rotation has no eigenvectors" and forget the exception.

**Scenario: determinant proofs.** If using the permutation expansion, show explicitly how the transpose replaces each permutation by its inverse and why the sign is unchanged. Do not declare determinants of transposes equal if that is the proposition being proved. In a coefficient-of-characteristic-polynomial proof, show why a non-identity permutation cannot select $n-1$ diagonal variable factors (a permutation cannot move exactly one index). This explains why the trace coefficient comes from the identity permutation. Avoid expanding general permutations term by term.

**Scenario: similar matrices and basis change.** If the columns of $P$ are the new basis in old coordinates, $x=Pu$ expresses the vector in the old coordinates. Thus the new coordinate vector of $Ax$ is $P^{-1}APu$. The equation is a coordinate derivation, not just a rearrangement of a similarity formula. Use consistent direction of $P$ and distinguish a matrix from the linear map it represents.

Read [Determinants and inverses](vectors-and-matrices/chapters/05-determinants-and-inverses.tex) and [Eigenvalues and eigenvectors](vectors-and-matrices/chapters/06-eigenvalues-and-eigenvectors.tex).

### 9.5 Differential Equations: method, admissibility and solution structure

Explain where the trial function, substitution or approximation comes from. Distinguish the exact solution space from particular constructions. Conditions such as nonvanishing factors, regular intervals, repeated roots, forcing resonance, and initial or jump data are essential. Do not conflate linearity of an operator with a linear dependence on the independent variable.

**Scenario: nonlinear separable equation.** For $y'=f(x)g(y)$, first record equilibrium solutions $y\equiv c$ when $g(c)=0$. On intervals where $g(y)\ne0$, divide and integrate. Do not report the divided equation as equivalent for all solutions; check domain and possible joining or uniqueness conditions when relevant. The equilibrium sentence prevents loss of solutions.

**Scenario: forced linear ODE.** The general solution of $L[y]=F$ is $y_p+\ker L$ once a particular solution is known (the same affine structure as a consistent matrix equation). When trying a trigonometric forcing, show how $L$ acts on the span of cosine and sine, and solve the small coefficient system. At resonance the ordinary coefficient system becomes singular; show the reason to modify the ansatz. Preserve the distinction between unbounded resonant response in the undamped model and the finite steady-state amplitude possible with damping. State modelling assumptions before interpreting limits.

**Scenario: perturbation.** Use the exact perturbation $\varepsilon$ and the solution of the linearized equation $\tilde\varepsilon$ as prescribed in AGENTS, with matching initial data. Show the expansion and indicate which terms are neglected and at what order, rather than silently replacing the exact equation by its first-order approximation. A stability calculation for the linearized equation should not be advertised as an unconditional nonlinear stability theorem.

**Scenario: discontinuous forcing.** Establish what is actually continuous from the equation and the kind of forcing under consideration. For $y''+py'+qy=F$ with bounded step forcing and regular coefficients, the usual piecewise classical solution has matching $y,y'$ (and may have a jump in $y''$). For a delta forcing in the same second-order equation with continuous $p,q$, the standard distributional matching has continuous $y$ and a jump in $y'$ equal to the delta coefficient (assuming no other singular terms). Do not generalize these statements to arbitrary order or to a first-order equation. Derive matching by the integrated equation or distributional balance in the appropriate setting. Distinguish equality of one-sided derivative limits from differentiability at the point; if necessary use continuity of the function and the mean value theorem.

Read the [primary sample](differential-equations/chapters/04-second-order-linear.tex), [Nonlinear first-order equations](differential-equations/chapters/03-nonlinear-first-order.tex), [Higher-order and discrete equations](differential-equations/chapters/05-higher-order-discrete.tex) and [Series solutions](differential-equations/chapters/06-series-solutions.tex).

### 9.6 Probability IA: identify the random objects and explain assumptions

Specify the underlying random variables/events, their support, the independence or conditioning assumptions, and existence of moments when used. Separate a probability identity from an asymptotic approximation. For each named distribution, present the parameters, support and mass/density with key properties at the point of use. Do not list formulas without explaining the model that produces them.

**Scenario: generating functions and branching.** Let $X$ be the offspring number with pgf $G(s)=\mathbb E[s^X]$ on $[0,1]$, and let $Z_n$ denote population size starting from one ancestor. Set $q_n=\mathbb P(Z_n=0)$. Conditional on $X=k$, extinction by generation $n+1$ occurs if all $k$ independent descendant processes are extinct by generation $n$, giving probability $q_n^k$ (including $k=0$). Averaging yields
$$
q_{n+1}=\sum_{k\ge0}\mathbb P(X=k)q_n^k=G(q_n),\qquad q_0=0.
$$
The events $\{Z_n=0\}$ increase, since extinction is absorbing; hence $q_n\uparrow q$, the eventual extinction probability. By continuity of $G$ on $[0,1]$, $G(q)=q$. If $s\in[0,1]$ is any fixed point, $q_0\le s$ and monotonicity gives $q_{n+1}=G(q_n)\le G(s)=s$ inductively. Thus $q$ is the **smallest** fixed point in $[0,1]$.

The recursion is only part of the result. Preserve the independence argument, monotone convergence of the probabilities, continuity, and minimality; none is interchangeable with the others. A later extinction criterion using $G'(1)$ needs its own analysis of convexity and degenerate distributions; in particular $X=1$ almost surely has mean one and no extinction. Do not state a critical/subcritical rule without its applicable exceptions.

**Scenario: convergence in distribution.** The condition concerns CDF convergence at continuity points of the limiting CDF, not necessarily at its jumps. Example: let $X$ equal $0$ or $1$ with equal probability, and $X_n$ equal $0$ or $1+1/n$, each with probability $1/2$. Then $X_n\to X$ in distribution, but $F_n(1)=1/2\ne F(1)=1$. This compact counterexample explains the exception far better than a repeated warning. If comparing different modes of convergence, identify implications and counterexamples rather than blurring almost sure, in probability, and in distribution.

Read [Discrete random variables](probability-ia/chapters/02-discrete-random-variables.tex), [Generating functions and branching](probability-ia/chapters/03-generating-functions-and-branching.tex) and [Limit theorems and sampling](probability-ia/chapters/05-limit-theorems-and-sampling.tex).

### 9.7 Vector Calculus: carry the geometry through the formulas

Distinguish tangent vectors from normal vectors, scalar surface integration from oriented flux, and an infinitesimal geometric picture from a rigorous change-of-variables theorem. State regularity, orientation, domain and boundary assumptions. Do not use differentials as ordinary numbers without explaining the relevant parametrization or measure factor when it is newly introduced.

**Scenario: parameterized surface.** For a regular surface patch $\mathbf r(u,v)$, the small tangent parallelogram is generated by $\mathbf r_u\,du$ and $\mathbf r_v\,dv$. Its area is
$$
dS=|\mathbf r_u\times\mathbf r_v|\,du\,dv.
$$
The cross product also gives the oriented vector element
$$
d\mathbf S=(\mathbf r_u\times\mathbf r_v)\,du\,dv
$$
for the chosen parameter orientation; reverse its sign if the prescribed orientation is opposite. Hence a scalar surface integral and a flux integral use different integrands. Do not write the flux formula with a magnitude that discards orientation. In a worked example give the actual parameter domain and show the cross product or the decisive simplification, not only the final value.

**Scenario: divergence theorem.** For a rectangular box, the face contribution of the $x$-component is
$$
\int\!\!\int [F_x(b,y,z)-F_x(a,y,z)]\,dy\,dz
=\iiint \frac{\partial F_x}{\partial x}\,dV
$$
by the fundamental theorem of calculus; with the corresponding contributions of $F_y,F_z$ this yields the theorem for the box. Explain the opposite outward normals. The cancellation of internal fluxes when adjacent boxes are combined motivates the result for more general regions, but a rigorous extension needs additional boundary/approximation arguments. Do not label the cancellation sketch a full general proof if those arguments are absent.

**Scenario: tensors.** Distinguish a component calculation in one basis from a transformation statement. Define the transformation matrix and the direction of transformation; track free and contracted indices. Check each term has the same free indices. Since the learner knows Einstein summation, explain a genuinely new contraction or transformation but do not repeatedly reintroduce the convention. Use a concise component expansion when it reveals the mechanism; verify covariance/invariance claims rather than trusting notational appearance.

Read [Surfaces and volumes](vector-calculus/chapters/02-surfaces-and-volumes.tex), [Integral theorems](vector-calculus/chapters/04-integral-theorems.tex) and [Tensors](vector-calculus/chapters/06-tensors.tex).

### 9.8 Dynamics and Relativity: distinguish model, derivation and interpretation

In mechanical problems, define the frame, coordinates, masses, forces, sign choices and conserved quantities where they enter. Derive from the governing law; do not treat a physical intuition as a substitute. Show the mathematical reduction and then interpret it. Check dimensions, limiting cases and whether a statement is about velocity, speed, acceleration, a coordinate, or an observed event.

**Scenario: central-force effective potential.** For a particle of mass $m$ in a potential $V(r)$, take $\ell=r^2\dot\theta$ to be specific angular momentum. Conservation of energy gives
$$
E=\frac m2(\dot r^2+r^2\dot\theta^2)+V(r)
=\frac m2\dot r^2+\underbrace{V(r)+\frac{m\ell^2}{2r^2}}_{V_{\rm eff}(r)}.
$$
The reduction eliminates the angular kinetic energy in favour of the conserved $\ell$ and turns radial motion into a one-dimensional energy problem. Allowed radii satisfy $E\ge V_{\rm eff}(r)$; at a turning point the radial velocity vanishes, not necessarily the total velocity. A circular orbit at $r=r_0>0$ requires radial equilibrium $V_{\rm eff}'(r_0)=0$ (with the compatible energy and angular momentum), and a strict nondegenerate minimum gives radial stability. Keep the distinction between specific angular momentum and angular momentum $m\ell$; the effective term is not a new fundamental interaction.

A diagram of $V_{\rm eff}$ and a horizontal energy level can show the allowed intervals and turning radii and should label them. Do not insert a diagram with an arbitrary well shape that contradicts the actual potential.

**Scenario: rotating coordinates.** For rotating axes with angular velocity $\boldsymbol\omega$, the transport rule is
$$
\left(\frac{d\mathbf u}{dt}\right)_{\!I}
=\left(\frac{d\mathbf u}{dt}\right)_{\!R}
+\boldsymbol\omega\times\mathbf u.
$$
With coincident fixed origins for simplicity, apply it first to position:
$\mathbf v_I=\mathbf v_R+\boldsymbol\omega\times\mathbf r$.
Then differentiate again using the same rule on each rotating vector:
$$
\begin{aligned}
\mathbf a_I
&=\mathbf a_R+\boldsymbol\omega\times\mathbf v_R
+\dot{\boldsymbol\omega}\times\mathbf r
+\boldsymbol\omega\times
(\mathbf v_R+\boldsymbol\omega\times\mathbf r)\\
&=\mathbf a_R+2\boldsymbol\omega\times\mathbf v_R
+\dot{\boldsymbol\omega}\times\mathbf r
+\boldsymbol\omega\times(\boldsymbol\omega\times\mathbf r).
\end{aligned}
$$
The uncombined intermediate line shows where the factor of $2$ comes from. When deriving inertial forces, move the extra acceleration terms to the other side of Newton's equation and multiply by $-m$; do not confuse the sign of the acceleration transformation with the sign of the fictitious forces. If origins accelerate, include the corresponding translational term. State the assumptions under which Euler or Coriolis terms vanish.

**Scenario: special relativity.** Specify the events being compared, coordinate ordering, units/convention for $c$, frame direction and metric signature. A Lorentz transformation converts coordinates of the *same event* between frames. To infer length contraction one measures endpoint events simultaneous in the measuring frame; to infer time dilation choose events on the same clock worldline. Do not merely manipulate $x'=\gamma(x-vt)$ or $t'=\gamma(t-vx/c^2)$ while changing which events are compared. Keep invariant interval and frame-specific coordinates distinct. For a worked problem, state which times and positions are assigned in each frame before plugging in numbers; a spacetime diagram may clarify the chosen events.

Read [Central forces](dynamics-and-relativity/chapters/04-central-forces.tex), [Non-inertial frames](dynamics-and-relativity/chapters/07-non-inertial-frames.tex) and [Special relativity](dynamics-and-relativity/chapters/08-special-relativity.tex).

## 10. Editing existing notes without losing learning

### 10.1 Different task modes require different baselines

| Request | Baseline | Permitted scope of change |
| --- | --- | --- |
| Write a chapter from Naylor | Actual assigned source plus established notation and prerequisites | Full coherent development; selectively expand hidden steps |
| Thorough source-alignment rewrite | Source and current personal chapter | Restore missing essential content, correct errors, reorganize, preserve additions |
| Style-drift audit | Current personal chapter | Improve exposition and consistency; preserve mathematics or its essence; do not import source material unless requested |
| Consolidate after learning | Current personal note and relevant learning record | Integrate useful insights in the appropriate place |
| Isolated clarification | Existing section and surrounding argument | Smallest coherent revision that solves the problem |
| Operational reference | Existing full course note | Condense for application; do not replace or shorten the permanent chapter |

Explicit instructions such as "no need to reference Naylor anymore" make the current note the sole content baseline for that task. This is not permission to delete every clarification that was not in the original lecture. Similarly, "rewrite in our style" is not an instruction to eliminate all optional insights or reduce every proof to exam length.

### 10.2 Audit before editing

For each section, read it as a learner and identify the actual defect. Classify issues using the following:

- **Mathematical:** missing hypothesis, wrong sign, invalid implication, missing exceptional case, circular proof, undefined variable.
- **Structural:** definition appears too late, duplicate explanation, proof separated from statement, an example interrupts an argument, abrupt introduction of a new topic.
- **Depth:** proof reduced to a conclusion, mechanical calculation expanded without purpose, new method not explained, important intermediate step hidden.
- **Language:** conversational filler, ambiguous antecedent, lengthy context without mathematics, repeated "key takeaway".
- **Visual:** long undifferentiated paragraph, overuse of bold/boxes, illegible diagram, display that exceeds the page, unnecessary numbering or fragmented heading hierarchy.
- **Integration:** a personal derivation appended out of place, notation differing from earlier sections, a reference broken by restructuring, old and new versions left side by side.

Fix the largest conceptual problem first. A paragraph that is mathematically confused needs to be rebuilt, not merely converted into bullets. A valid, economical proof may need no rewrite at all. Respect already excellent sections; consistency does not require superficial rewriting of everything.

### 10.3 Preserve useful mathematical differences

Before deleting an alternate proof or extra example, ask what it adds:

- Is it a reusable technique different from the main proof?
- Does it explain a previously difficult step?
- Does it exhibit a case not handled by the main example?
- Does it reflect a deliberate learner preference?
- Does it connect two concepts in a way that helps future problem solving?

If yes, retain and integrate it. If it repeats precisely the same argument in different prose, merge it. If provenance or purpose is unclear, err toward preserving the mathematics or state the uncertainty. Do not arbitrarily remove useful content simply because a later source omits it.

Example: the learner asks why $PD=AP$. Replace a too-compressed diagonalization explanation with the column display in §7.5, then return to the existing proof. Do not append a chat-length explanation after the entire chapter, and do not delete a requested worked example to make room for it.

Example: a long series-solutions section intermingles power series recurrence, log solutions, convergence and source citations. Rebuild the logical sequence as in §7.4; relocate examples to their corresponding cases. Keep the recurrence and the actual proof of the second-solution statements supplied in the note. Remove an external citation only when it is redundant or the user has requested removal; if an argument remains distinctive and requires attribution, handle provenance honestly.

Example: the learner has supplied an independent coset proof. If it is valid and teaches the same local equality, use it as the proof or a compact alternative if it brings a genuinely different idea. Do not automatically replace a correct personal proof by the lecturer's argument. If it is incomplete, explain the missing step in mathematical prose and repair it without changing the insight unnecessarily.

### 10.4 Consolidating interactive learning

A discussion often contains wrong guesses, successive hints, repeated explanations, and finally an insight. Extract the mature mathematical argument, not the chronology of discovery.

Suppose a discussion spans several exchanges about why a repeated root gives $xe^{\lambda x}$, how a coefficient is related to $P'(\lambda)$, and whether this is merely a trial. The permanent note should retain the differentiation identity, repeated-root condition and independence argument, perhaps with the detuning motivation. It should not say "we were initially confused" or reproduce every question and response. The py notebook is the appropriate place to retain the exploratory history.

If the learner's confusion reveals a real conceptual risk, a brief remark is valuable even when not part of the original lecture. For instance, after deriving similarity, clarify that a vector's coordinates change while the underlying vector and map do not. After a limit criterion, give the exact counterexample that prevents a false converse. Such clarification is a substantive addition, not filler.

Do not falsely personalize an agent-supplied argument ("my proof", "we discovered", "completed") or infer progress. Prepared notes, reviewed notes and studied notes are different categories. Follow the repository's actual tracker and do not change it solely because notes have been written.

### 10.5 Source attribution and corrections

The permanent note is a synthesis. The course source can be credited at the document level; repeating "Naylor says" before every result is unnecessary. Do not copy lecturer numbering or long passages. Routine mathematical statements do not require repeated inline credits. Attribute distinctive borrowed arguments, nonroutine examples or uncertain provenance where needed. A reference should help locate the mathematical content, not interrupt a proof.

Use descriptive local references and meaningful labels. Cross-subject references should identify the subject and mathematical concept. Do not make one course depend on an obscure source page number to understand its main argument. If a standard general theorem is fully developed in its natural subject, a short local statement or reference may suffice; ensure the present derivation still makes sense.

If correcting source or existing-note mathematics, document the correction in the change summary when material. Distinguish an actual mathematical error from a stylistic preference. If source interpretation or an essential proof remains uncertain, leave an explicit todo and report the issue instead of making up a plausible derivation.

### 10.6 Rewrite at the right granularity

- A sentence-level weakness calls for a sentence-level fix.
- A proof that mixes directions or cases needs a coherent replacement proof, not isolated insertions.
- A section with duplicate definitions and out-of-order arguments needs restructuring as a whole.
- A chapter with accumulated style drift needs a coverage-preserving pass through all its sections and a final consistency pass across the chapter.
- A multi-chapter rewrite must also compare notation and dependencies between chapters.

Avoid mass substitutions that are blind to mathematical context. A symbol may denote a different object in a later chapter; "replace all" can corrupt formulas. Preserve the document's established labels, numbering, assets and reading copy conventions unless changes are justified.

## 11. LaTeX and page design

### 11.1 Match the repository, not a new template

Use the existing [preamble](preamble.tex), vendor header, article layout, environments and subject document. Read them before introducing commands. Keep A4, the existing Computer Modern font and margins, statement styles and page-break conventions as prescribed by AGENTS. Do not install a fresh visual system or change global typography to solve a local paragraph problem.

Use the established environments: defi, thm, prop, lemma, cor, eg, remark, proof. Use actual supported syntax rather than assuming an optional title argument works for every custom environment. Use labels and references in the conventions of the target chapter. For Cambridge, descriptive local naming is preferred over lecturer numbering; the textbook-specific Analysis rules in AGENTS are separate.

A representative local structure (adapt it to the surrounding chapter; this is not a new preamble):

~~~latex
\subsection{The solution set of a linear system}

\begin{prop}
    Suppose that $Ax=b$ is consistent, with a particular
    solution $x_0$. Its solution set is $x_0+\ker A$.
\end{prop}
\begin{proof}
    By linearity,
    \[
        Ax=b \iff A(x-x_0)=0 \iff x-x_0\in\ker A.
    \]
\end{proof}

By rank-nullity, this affine space has dimension
$n-\operatorname{rank}A$, where $A$ has $n$ columns.
~~~

A source-file heading is not needed before every proposition. Insert this into the natural section rather than create overlapping coverage. The notation and field should have been introduced in the chapter.

### 11.2 Equations

Use inline math for short symbols and routine relationships. Use display math for a central definition, a decisive equation, a chain too long inline or a result referenced later. Use align/aligned for multi-line mathematical development, with alignment at the logical relation. Avoid a sequence of separate display environments for lines of the same calculation. Prefer standard notation already used in the subject.

For example, in an eigenvalue calculation, use a single aligned display for the determinant, factorization and polynomial rather than disconnected displays with verbal filler between them. Put the eigenvalues on the next line or in a brief sentence if that is the conclusion. Keep the relation sign or equivalence accurate throughout. Don't write an equality between expressions that differ by a determinant-sign convention, missing factor, or unannounced approximation.

Avoid sprawling one-line matrices or equations. Break them at meaningful operators, not in the middle of a factor or subscript. Use local notation if genuinely useful, not arbitrary $c,s$ abbreviations for cosine and sine that make a worked example harder to read. Keep matching delimiter sizes and correct spacing for differential notation. Use `\operatorname` for named operators in accordance with established macros, and avoid creating global macros for one-off notation.

### 11.3 Page rhythm

A reading PDF should allow the eye to find definitions, results, proof mechanisms and examples quickly. Achieve this through the existing mathematical hierarchy, paragraph breaks at conceptual transitions and a few well-chosen displays.

Common anti-patterns:

- a page-long paragraph that actually contains several separate mathematical objects;
- five tiny headings on one page where two paragraphs would suffice;
- a display after every clause, causing fragmented reading;
- excessively tall summary boxes that repeat the theorem;
- nested lists in proofs whose structure is better shown in equations;
- tables crammed into the margins or tiny text used to fit them;
- bulky generic “method” banners and decorative numbering;
- figures drifting to unrelated pages or splitting a short proof without purpose.

Fix the content and hierarchy before altering spacing. Avoid manual negative vertical spacing, arbitrary page breaks and changes to shared margins. A natural break at a long result may be useful; forcing every proposition to a new page is not.

### 11.4 Figures, tables and labels

Use the figure tooling and conventions already established in the subject. Keep diagrams sparse, mathematically correct and legible in print. Label axes, orientations, points, vectors and domains as needed. A table should fit the existing page; use compact column titles and prose for long qualifications. Do not shrink text to hide a bad table.

Preserve important figure and equation references across edits. Check labels are unique in the intended document, and use the right kind of reference for the environment: some upstream math statement environments are unnumbered. A bare label in such an environment can resolve to the surrounding section; follow the established convention rather than inventing a numeric result label.

Use the shared preamble only for genuinely reusable support. A local figure or calculation does not justify global changes. Keep temporary artifacts, proof scratch work and build files out of the permanent source.

## 12. Verification, publication and acceptance

### 12.1 Content audit (required for a thorough rewrite)

Compare every unit in the assigned source (or old note in a source-independent audit) against the final note. Use a temporary ledger like this:

| Item | Current location | Decision | Verification |
| --- | --- | --- | --- |
| Definition and hypotheses | target section | retained / clarified | matches exact data and conditions |
| Main proposition | target proof | retained / expanded | proof complete and uses correct assumptions |
| Exceptional case | separate item or remark | retained | edge conditions stated |
| Worked example | example group | retained / merged | calculations and answer checked |
| Learner's alternate proof | following proposition | retained / integrated | mathematical difference survives |
| Duplicated commentary | none | omitted | no unique mathematical content lost |
| Difficult source derivation | proof or explicit todo | clarified / unresolved | source consulted; status accurate |

A meaningful omission must have an editorial reason. An entire source result is not "routine algebra". A source example illustrating an exceptional case is not redundant with a normal case. Preserve even optional material when it is part of the user's personal learning record and has mathematical value.

Ask:

- Are all source sections within the requested boundaries covered, including the final subsection?
- Are proof details and example mechanisms retained, not just theorem statements?
- Have user-added details survived?
- Has unrelated material outside the scope remained untouched?
- Are cross-chapter prerequisites, notation and dependencies consistent?
- Does the final chapter make sense without reopening chat or Naylor to fill ordinary reasoning gaps?

### 12.2 Mathematical audit (read the finished text as a skeptic)

For each definition, result, proof, derivation and example:

1. Check domains, dimensions, quantification, field, regularity, signs, constants, index ranges and units.
2. Check all directions of equivalences and logical implications.
3. Check for division by zero, empty sets, zero vectors, degenerate parameters, repeated roots, exceptional distributions, boundary cases and orientation.
4. Verify that existence, uniqueness, exhaustion, convergence, independence and admissibility are actually established where asserted.
5. Recompute representative nontrivial algebra and all changed final numerical answers. Substitute solutions when appropriate.
6. Check limit operations, interchange of derivatives/integrals/sums, and approximations; name or state the necessary justification.
7. Check examples/counterexamples against exactly the hypotheses they purport to illustrate.
8. Check any intuitive or geometric proof's scope. Distinguish exact proofs from heuristic extensions.
9. Make sure a later theorem was not used circularly.
10. Check statements in summary tables or boxes against the full development.

A successful compilation cannot detect most mathematical errors. A correct calculation cannot rescue a theorem with omitted hypotheses. A plausible textbook-looking note is not enough.

### 12.3 Exposition audit

Read continuously, without relying on the underlying source. Try to reconstruct the decisive step of each proof or derivation. If you have to think "because I happen to remember the lecture", add the missing mathematical reason. If you encounter a repeated explanation within a page, integrate it. Check that examples follow naturally from the theory and that fresh mathematical objects are introduced before use.

Perform a separate pass for paragraph size, headings, lists and displays. Consider whether a two-part proof should be visibly split; whether an important calculation should be aligned; whether a matrix-column picture can replace explanatory prose; whether a large block is really several environments; and whether similar examples can be grouped.

Compare two representative portions against the actual approved writing sample: one general development and one routine application. The general development must be just as reconstructible; the routine application must not be padded by re-proving the theory.

### 12.4 Build and inspect

Follow AGENTS and the repository's current build system; verify actual subject targets and chapter inclusion. Typically:

~~~sh
make <subject>
make publish-pdfs
~~~

The first command is schematic: replace the placeholder with the verified target name. Use the supported workflow for all changed subjects; do not adopt a new build system. When publishing, update only the relevant reading copies and preserve unrelated PDFs and existing concurrent edits. Verify the refreshed copies correspond to the intended source changes. Never commit build-directory PDFs, auxiliary files or environment-specific clutter. Do not manufacture a successful build claim when TeX or another prerequisite is missing.

Inspect the compiler output for new errors, missing references, overfull displays/boxes and missing files. A zero exit code is not enough. Inspect the actual edited reading pages, including transitions from neighbouring chapters, tables, long proofs, matrices, and diagrams. Ensure no clipping, unintended blank gaps, incorrect references or unreadable figure labels. Check that the table of contents reflects structural changes. Iterate repairs and rebuild. If visual inspection is unavailable, say so.

If editing only Markdown workflow instructions, a course PDF rebuild is not needed unless the project explicitly requires it; verify Markdown links, examples and formatting instead.

### 12.5 Synchronize safely

Read the latest files again or check the branch head before publishing. Preserve concurrent learner edits. Commit the requested changes and required reading PDFs following AGENTS; push to the existing branch without force. Update only intended paths. If a push is rejected or the head has changed, reconcile against the new head instead of overwriting. Report failures and limitations explicitly.

The final change report should be brief but substantive:

- name the subjects/chapters and actual scope;
- describe the major mathematical/editorial improvements;
- mention substantive corrections, intentional omissions or decisions that need learner review;
- state whether the sources and compiled reading copies were verified;
- link the updated repository file(s) or commit;
- identify anything unresolved or not synchronized.

Do not imply a chapter has been studied when it was prepared or edited. Do not imply all files were audited if only a sample was read.

### 12.6 Acceptance rubric

Do not treat this as a score to maximize. Every criterion is a gate for a final-quality permanent note.

| Criterion | Fails | Meets standard |
| --- | --- | --- |
| Mathematical correctness | Missing conditions, invalid inference, wrong signs, unchecked identities | Correct precise statements and arguments at the stated level |
| Coverage | Prominent results only; lost examples, proof mechanisms or personal material | All essential source/baseline content accounted for |
| Reconstructibility | Reader must recall lecturer's skipped reasoning | Decisive steps are visible; prior results invoked explicitly |
| Economy | Chat transcript, redundant recap, mechanical algebra everywhere | Concise prose and purposeful displays; no loss of reasoning |
| Coherence | Abrupt shifts, duplicate definitions, unrelated additions | Logical dependencies and motivations form a continuous development |
| Example quality | Routine manipulations dominate, exceptions missing | Each example performs a distinct mathematical job |
| Formatting | Dense walls, gratuitous headings, awkward boxes, cramped displays | Familiar statement–proof–example structure, clear print hierarchy |
| Preservation | Overwrites intervening edits, deletes meaningful insight, invents ownership | Learner's work retained and provenance/status accurate |
| Verification | Unchecked math or falsely claimed build | Coverage, math, source, rendering and synchronization checked or limitations stated |

**Hard stops:** if the actual source is necessary but unavailable; if an essential claim cannot be verified; if current personal edits cannot be recovered; if the synchronization would overwrite someone else's work. Resolve the issue or report that portion as incomplete. Do not lower the quality bar silently to finish a batch.

## 13. Reference chapters and calibration exercises

### 13.1 Reference map

Read the primary sample in full before drafting. Then select the most relevant comparison chapters for the nature of the new material. Read the actual section rather than treating this table as evidence that a proof is present or as an immutable description of a changing repository.

| Reference | What to study as a writer |
| --- | --- |
| [Writing samples](writing-samples.md) | Exact scope and distinctive features of the learner-approved model |
| [DE: second-order linear ODEs](differential-equations/chapters/04-second-order-linear.tex) | General development, characteristic roots, completeness, detuning, compact applications |
| [DE: nonlinear first order](differential-equations/chapters/03-nonlinear-first-order.tex) | Conditions, exact versus approximate equations and qualitative interpretation |
| [DE: higher-order and discrete equations](differential-equations/chapters/05-higher-order-discrete.tex) | Recurrence structure, operator calculations and examples |
| [DE: series solutions](differential-equations/chapters/06-series-solutions.tex) | Indicial/recurrence structure, separate exceptional cases, avoiding long mixed paragraphs |
| [V&M: determinants and inverses](vectors-and-matrices/chapters/05-determinants-and-inverses.tex) | Algebraic properties, proof mechanisms and rank/geometry classification |
| [V&M: eigenvalues and eigenvectors](vectors-and-matrices/chapters/06-eigenvalues-and-eigenvectors.tex) | Distinct eigenspaces, basis construction, column illustration, orthogonalization |
| [Groups: dihedral and symmetric groups](groups/chapters/02-dihedral-and-symmetric.tex) | Construction, relations, normal forms and distinctness |
| [Groups: cosets and Lagrange](groups/chapters/03-cosets-and-lagrange.tex) | Short structural lemmas, partitions, reusable proof steps |
| [Numbers and Sets: elementary number theory](numbers-and-sets/chapters/02-elementary-number-theory.tex) | Euclidean invariant, Bézout, congruence constructions |
| [Numbers and Sets: real numbers](numbers-and-sets/chapters/03-real-numbers.tex) | Logical proof architecture and quantitative estimates |
| [Analysis IA: limits and convergence](analysis-ia/chapters/01-limits-and-convergence.tex) | Quantifiers, hypotheses and sequence arguments |
| [Analysis IA: differentiability](analysis-ia/chapters/03-differentiability.tex) | Precise local expansions and proofs |
| [Analysis IA: integration](analysis-ia/chapters/05-integration.tex) | Distinct proof mechanisms and technical assumptions |
| [Probability IA: discrete random variables](probability-ia/chapters/02-discrete-random-variables.tex) | Definitions, assumptions and conditional calculations |
| [Probability IA: generating functions and branching](probability-ia/chapters/03-generating-functions-and-branching.tex) | General recursion, fixed points, extinction cases |
| [Probability IA: limit theorems and sampling](probability-ia/chapters/05-limit-theorems-and-sampling.tex) | Modes of convergence, interpretation and counterexamples |
| [Vector Calculus: surfaces and volumes](vector-calculus/chapters/02-surfaces-and-volumes.tex) | Parametrizations, geometric meaning and integration factors |
| [Vector Calculus: integral theorems](vector-calculus/chapters/04-integral-theorems.tex) | Orientation, local proof and heuristic extensions |
| [Vector Calculus: tensors](vector-calculus/chapters/06-tensors.tex) | Consistent component notation and transformation laws |
| [Dynamics and Relativity: central forces](dynamics-and-relativity/chapters/04-central-forces.tex) | Conserved quantities, effective potential and interpretation |
| [Dynamics and Relativity: non-inertial frames](dynamics-and-relativity/chapters/07-non-inertial-frames.tex) | Transport rule, consequential intermediate terms and signs |
| [Dynamics and Relativity: special relativity](dynamics-and-relativity/chapters/08-special-relativity.tex) | Frame conventions, events, invariant quantities and physical assumptions |

Supplementary workflow: [AGENTS.md](AGENTS.md), [revision workflow](REVISION_WORKFLOW.md), [proof anticipation](PROOF_ANTICIPATION.md), [exercise workflow](EXERCISE_WORKFLOW.md). The interactive and exercise workflows govern the learner's experience, not the final length of permanent notes.

### 13.2 Practical calibration exercises for a new agent

These are self-checks, not tasks to assign to the learner or extra sections to append to a course.

**A. Restore a missing proof mechanism.** Take the sentence "If the roots coincide, use $xe^{\lambda x}$." Rewrite it as a permanent-note result. Check that it connects the calculation to $P'$ and explains completeness. Compare with §7.2 and the actual approved chapter. Then write a separate routine application no longer than needed.

**B. Compress safely.** Take a verbose proof that first shows every $c\in aH$ satisfies $cH=aH$ and then repeats the entire calculation for two cosets. Replace the latter duplication by an explicit use of the established fact. Check that the inverse inclusion and the intersection argument remain. Compare §6.4.

**C. Preserve a delicate hypothesis.** Rewrite the chain-rule product of difference quotients without dividing by an intermediate increment that could be zero. Locate where continuity is needed. See §6.6. If your note cannot handle this without saying "assume $k\ne0$", revisit the proof.

**D. Choose the useful matrix display.** Explain the eigenbasis criterion using the columns of $AP$ and $PD$. Verify necessity and sufficiency and where invertibility enters. Do not merely prove one direction. Then integrate it into the existing diagonalization section without duplicating it.

**E. Separate proof and interpretation.** Derive the divergence theorem for a rectangular box. Explain the internal-face cancellation for unions, and label a sketch of the general-region extension accordingly. Check the outward normal signs. Make sure the note does not pretend to prove more than it has.

**F. Make a probabilistic exception visible.** Write the branching fixed-point argument and explain why the smallest fixed point is the relevant one. Test deterministic one-offspring reproduction. If your conclusion says any mean at most one implies extinction without qualification, the theorem statement needs repair.

**G. Review an existing note.** Identify three forms of style drift in a hypothetical page: a long mixed proof/remark block, a compact formula with no mechanism, and a routine example expanded into six redundant paragraphs. Rebuild the first using statement/proof/remark structure, expand the second at the mathematical bottleneck, and compress the third. Check that none of the mathematical content or unique examples has vanished.

**H. Check what the status means.** Imagine preparing a complete chapter before the learner begins the course. The writing and publishing checklist may be fully satisfied, but the learning tracker must not be advanced on that basis. Conversely, a user may have completed a proof in chat that is too routine to merit a permanent-note addition. Keep epistemic status and editorial status distinct.

### 13.3 A compact execution checklist

Before drafting:

- [ ] Latest AGENTS, this handbook, writing sample and actual primary sample read.
- [ ] Current note, adjacent context, preamble and exact scope verified.
- [ ] Source pages read when source-based; existing notes used alone when requested.
- [ ] Mathematical inventory and personal additions identified.

While drafting:

- [ ] Use concept-driven order and our statement environments.
- [ ] Preserve hypotheses, proofs, decisive intermediate calculations and exceptional cases.
- [ ] Expand where understanding depends on it; compress routine operations and duplication.
- [ ] Keep useful examples, counterexamples, alternative approaches and learner insights.
- [ ] Distinguish proof, heuristic, approximation, source statement and unresolved issue.
- [ ] Avoid lecture numbering, unnecessary headings, filler, indiscriminate boxes and chat narrative.

Before delivery:

- [ ] Compare final content with the entire source/baseline range.
- [ ] Check mathematical correctness and reconstructibility.
- [ ] Audit consistency and page readability against the primary sample.
- [ ] Build, inspect and publish changed notes as instructed.
- [ ] Preserve concurrent work, commit and push; report limitations honestly.

The standard is one continuous, mathematically exact notebook: clear enough to learn from, compact enough to return to, and faithful enough that the learner's accumulated understanding is never sacrificed for cosmetic uniformity.
