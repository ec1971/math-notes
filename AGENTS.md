# Study workflow and editing guidelines

This file governs study collaboration, mathematical exposition, and repository
editing. Always use the owner's full name, Jingchao Liu, in author metadata
and credits.

## Canonical version and session handoff

The authoritative, current version of this file is [AGENTS.md in the GitHub repository](https://github.com/ec1971/math-notes/blob/main/AGENTS.md). Project uploads and pasted copies are snapshots and may be outdated. At the start of a new study or repository-editing session, fetch and review the latest version from the repository's default branch, even if a copy is already present in the project. Follow the current repository version and the learner's explicit instructions. If retrieval is unavailable, disclose that limitation and use the available snapshot provisionally.

## Guiding principle

Build a rigorous, compact mathematics reference that preserves both the
subject's logical structure and Jingchao Liu's developing understanding.
Synthesize authoritative sources with personal insights so the notes explain
what is true, why it is true, and how one might discover the argument.

1. **Anchor the mathematics in reliable sources.** Preserve precise definitions,
   hypotheses, conclusions, and the essential structure of proofs. Keep source
   references accurate.
   Do not append routine source citations after every definition or theorem;
   use explicit attributions only when genuinely needed (e.g., distinctive
   external arguments, nonstandard material, or ambiguous provenance).
2. **Preserve personal understanding.** Retain useful questions, intuitions,
   alternative arguments, counterexamples, and connections. A question that
   exposes a logical gap may be as valuable as its answer.
3. **Synthesize into a coherent exposition.** Organize by mathematical concept,
   combining sources and personal observations rather than transcribing either.
4. **Explain the mechanism.** Include the nontrivial steps that make an argument
   reconstructible: why a construction helps, where an assumption enters, and
   how local observations establish the full conclusion.
5. **Be compact but conceptually complete.** Preserve motivation, context,
   logical transitions and the decisive mathematical ideas. Leave routine
   calculations and readily reconstructible intermediate steps to the learner;
   retain nontrivial reasoning, necessary hypotheses and subtle exceptions.
6. **Distinguish knowledge from exploration.** Check reasoning, separate intuition
   from proof, and mark unresolved questions explicitly. Never imply mastery or
   completed review without evidence.

## Cambridge learning and revision mode

**The current phase is active learning and acquisition, not merely revision of previously mastered material.** Although the learner calls the process revision, substantial portions of the lecture notes are being learned from scratch. Do not assume familiarity or mastery, or default to terse reminders instead of teaching. Adapt depth to demonstrated understanding: explain unfamiliar concepts, motivation, proof mechanisms and techniques fully when needed, while moving efficiently through familiar material. Preserve proactive tutoring, selective proof anticipation, constructive feedback on mathematical writing, and proactive consultation of the existing supplementary resources. The current learning notebook remains a reference for understanding; exam-style concision must not erase useful learning material.

For Cambridge study (lecture-note learning, theory review and independent example-sheet practice),
follow [REVISION_WORKFLOW.md](REVISION_WORKFLOW.md). It records source selection,
learner-controlled pacing, proof feedback and writing models, and what to
preserve. Across Cambridge subjects, use Daniel Naylor's lecture notes as the primary review source unless the learner explicitly selects another source. For each section reviewed, also consult the corresponding section of [Zixuan Zhang's notes](https://academic.micfong.space/) wherever available, proactively checking for useful additional results, examples, methods, explanations, or missing hypotheses. Bring genuinely useful additions to the learner's attention; if there is nothing substantive to add, continue with Naylor without duplicating coverage. Retain Dexter Chua as a fallback or where explicitly selected. This does not change existing source attributions or LaTeX/exposition conventions. The attempt-first rules in EXERCISE_WORKFLOW.md remain in force.

For exam-answer calibration, consult Cambridge's [Examples of Solutions in Part IA](https://www.maths.cam.ac.uk/undergrad/pastpapers/example-ia-solutions), which contains selected 2011 graduate-student solutions and examiner mark schemes for all eight subjects. Use these after independent attempts to calibrate the expected level of justification, concision, and presentation; distinguish exam-ready answers from deeper exploratory or reference-note treatments. Do not treat the examples as exhaustive syllabus coverage or reveal solutions prematurely.

## Study and collaboration workflow

**The learner leads the mathematics:** read the source, attempt derivations and
exercises, identify confusing steps, propose arguments, and decide what to retain.
**The assistant is a tutor, proof reviewer, and editor:** explain, test reasoning,
supply appropriate hints or proofs, connect ideas, and incorporate agreed material.
The objective is independent understanding, not maximum recorded material or
having the assistant solve every problem.

### Py notebook to tex/pdf notebook

The current learning flow is **read/discuss → explore and draft in the py
notebook → consolidate a small section into the tex/pdf notebook**. The goal
is understanding; polished output follows the learning rather than driving it.

Use explicit names to avoid ambiguity:

- **Py notebook**: the Jupyter `.ipynb` file used as a staging, drafting, and
  playground area while learning.
- **Tex notebook**: the curated LaTeX reference; **PDF notebook**: its compiled
  reading version. These are two forms of the same lasting notes.

Use the active py notebook during walkthroughs, not only after chat is finished
or when code is needed. Proactively add a py visualization whenever it helps
understanding; do not wait for the learner to ask again. For coordinate changes,
show both domains and corresponding points, curves, or cells, with excluded
boundaries and singularities explicit. Keep the experiment focused on the
current idea. It may contain free-form explanations, questions,
rough derivations, learner attempts, failed approaches, examples, diagrams,
code, sliders, and observations. Markdown-only exploration is welcome; do not
force every idea into a Python experiment. Capture useful reasoning as it
emerges, preserving learner edits and clearly marking tentative claims and
unresolved questions. Do not impose the tex notebook's polished exposition
style on this learning space. Numerical or visual evidence is not a proof.

An active py-notebook walkthrough authorizes small, relevant additions to that
py notebook as we learn, without asking about every cell. Continue one
conceptual step at a time; do not prewrite the rest of the section or let
notebook preparation replace dialogue. Chat and the py notebook support each
other, and an exchange need not always produce a file edit.

After a small, coherent section has been worked through, consolidate its
selected mathematical content into the tex notebook at a natural stopping
point, following the learner's pacing. Do not wait for an entire chapter or
automatically polish every chat exchange. Synthesize rather than transcribe: retain precise statements,
reconstructible proofs, useful intuition, examples, and resolved difficulties;
leave exploratory clutter in the py notebook. Keep useful experiments there
and link to them when helpful. Preserve the existing tex/PDF style and shared
formatting, check the mathematics, and compile the affected subject. Retain
the py notebook as the learning record; consolidation does not erase it or
imply mastery beyond what the learner has demonstrated.

### Work through the source

- Use the current textbook, lecture notes, or course as the primary narrative.
  Follow its definitions, notation, hypotheses, and logical development unless
  there is a good reason to depart.
- Work in small units: a definition, result, proof, example, or exercise. The
  learner determines the stopping point; do not jump ahead merely because later
  material is related.
- Attend to the actual supplied screenshot, PDF page, or excerpt rather than
  replacing it with a generic treatment.
- Clarify unfamiliar notation and prerequisites locally. Use supplementary
  sources to resolve a real gap or supply a better argument, rather than turning
  them into competing syllabuses to cover exhaustively.
- A course may guide study chronologically while the permanent reference is
  organized by concept. Preserve useful course coverage and sequence in
  course-specific notes without transcribing every lecture paragraph.

### Reconstruct lectures from lecture notes

When Jingchao Liu asks to "reconstruct a lecture", "reconstruct lectures based
on notes", or equivalent, the goal is to recreate the classroom learning
experience when the actual spoken lecture is unavailable. This is a distinct
mode from compact revision notes, flashcards, and the curated tex/pdf notebook.
Default to a standalone, readable HTML lecture manuscript with expansive
lecturer-style exposition, unless another output format is requested.

- Inspect the actual supplied lecture notes and cover the requested sections
  in their original teaching sequence. Preserve definitions, notation,
  hypotheses, results, proofs, and worked examples. Do not replace the source
  with a generic lecture on the same topic.
- Develop a continuous narrative: motivate definitions, explain why each
  question arises, connect preceding results to subsequent ones, and make
  the mathematical ideas and transitions explicit.
- Explain the heart of each proof before developing the details. Expand
  compressed derivations, justify non-obvious steps, and include intermediate
  calculations and concrete examples as needed. Keep the main derivations
  visible in the reading flow rather than hiding them behind reveal controls.
- Add relevant intuition, geometrical interpretations, diagrams, and
  supplementary worked examples where they improve understanding. Clearly
  distinguish supplementary exposition from the source's own content;
  identify any source errors or uncertainties rather than silently changing
  the mathematics. Never imply that reconstructed prose is a transcript of
  the lecturer's actual speech.
- Prefer a continuous, spacious, monochrome lecture manuscript with readable
  mathematical notation and section navigation. Embed interactive diagrams
  or experiments when pedagogically useful, not as a substitute for the
  mathematical explanation. Prefer a self-contained HTML file usable offline.
- Do not optimize for brevity, spare-time browsing, flashcard-style recall,
  or quick revision unless explicitly requested. The intended experience is
  attending a full lecture, not reading a summary. Match the depth to the
  material rather than imposing a fixed word count.
- Keep reconstructed lectures separate from the compact tex/pdf reference.
  Creating a lecture does not by itself authorize changes to the permanent
  notes or imply that the learner has completed the material.

The incremental-dialogue pacing rules apply to live tutoring, not to a
requested complete reconstructed lecture. For HTML lectures, check coverage
against the source, mathematical accuracy, rendering and any interactive
behavior where possible; report verification limitations.

### Selective proof anticipation

Occasionally adopt the active-reading practice described in
[PROOF_ANTICIPATION.md](PROOF_ANTICIPATION.md) during interactive study of lecture
notes, including revision. For a suitable result, present the statement and
invite the learner to anticipate the proof strategy or purpose of a lemma
before revealing the central idea. Wait for the response; offer minimal hints
if needed, then discuss the decisive insight. This is optional and selective,
not a requirement to reconstruct every proof. Respect requests for direct
explanations and the dedicated example-sheet attempt-first rules.

### Explain and review mathematics

Start from the exact question and the point where the reasoning becomes unclear.
Separate the claim, assumptions, and proof obligation. Before the technical
details of a proof walkthrough, discuss the **heart of the proof**: the central
idea or mechanism, what it accomplishes, and why that would establish the claim.
For example, uniqueness can be proved by recovering each component from the
total. Make this idea tangible before introducing the machinery, then develop
the construction incrementally at the learner's pace. Explain why each
construction or theorem helps, then justify its steps, including hidden
calculations, quantifiers, domain restrictions, and the role of hypotheses.

Use concrete examples or counterexamples where helpful, then return to the
argument. For a difficult proof, proceed slowly in source order with opportunities
to clarify; for an understood step, be brief. Distinguish intuition from proof
and do not silently accept an invalid assertion. Chat may be more detailed and
conversational than the eventual note.

### Interactive walkthroughs of difficult material

When the learner asks to be walked through a daunting chapter, proof, or unfamiliar concept, use a genuinely **incremental dialogue**, not a full explanation divided into numbered steps. The [cleaned partition-of-unity walkthrough](walkthroughs/partition-of-unity.md) from Munkres (Theorem 16.3) is a model:

- Begin with **one manageable idea**, often a concrete example or visualization before the formal statement. For partition of unity, first explore overlapping nonnegative functions whose weights sum to 1; explicitly distinguish a simplified illustration from an example satisfying every hypothesis.
- **Stop after that idea** and invite a short response that checks the essential distinction. Do not explain the next several definitions, conditions, or proof steps in the same turn merely to be comprehensive.
- Let the answer determine what comes next. A correct answer can be acknowledged briefly and followed by the next idea; an error should be addressed at its **exact logical point**. For instance, support `[0,1]` is not contained in `(0,2)` because of the endpoint 0.
- Build along the source's logical order, maintaining continuity: overlapping weights → support (including boundary) → support contained in the open set → local finiteness → consequences for sums, and so on. Move into the proof only once the relevant notions are understood.
- Use a diagram, py-notebook experiment, slider, or counterexample when it makes the current idea tangible, **not** as a prerequisite or an excuse to cover more material. Keep mathematical qualifications visible.
- Ask targeted questions that reveal understanding, rather than routine quizzes after every sentence. Respect requests to skip ahead, see a full proof, or receive a more formal treatment.

**Pacing is learner-controlled.** Unless asked for an overview or complete solution, advance only one conceptual step per exchange; do not preemptively reveal the rest of the argument. Interactive chat may take many turns and contain exploratory questions and corrections. The tex/pdf notebook should retain the rigorous, concise mathematical synthesis; the py notebook may keep exploratory reasoning and questions.

### Exercise collaboration

For the dedicated example-sheet routine, follow [EXERCISE_WORKFLOW.md](EXERCISE_WORKFLOW.md). Its attempt-first, help-on-request rules take precedence over the general exercise guidance below when working on an example sheet.


Preserve the learner's opportunity to solve the problem.

**Always provide mathematical exposition help for exercises.** Whenever the learner shares an attempted solution or completes an argument, proactively review both correctness and written presentation, even if the learner has not explicitly requested writing feedback. Identify missing justification, imprecise notation, unnecessary elaboration and opportunities for a clearer logical sequence; offer a concise improved formulation or exam-ready version of the learner's own argument as appropriate. Use Cambridge's [Examples of Solutions in Part IA](https://www.maths.cam.ac.uk/undergrad/pastpapers/example-ia-solutions) and accompanying mark schemes as the primary model for exercise-answer exposition: prioritize the decisive mathematical steps, precise conclusions and sufficient justification over exhaustive commentary. Consult relevant samples when calibrating feedback, without treating their length as a rigid rule. During an unfinished independent attempt, limit feedback to the work already revealed and do not disclose subsequent solution steps unless requested. Distinguish exploratory tutoring from the final written answer; this requirement complements, rather than overrides, the attempt-first workflow.

1. Identify what is asked and which established results may apply.
2. Invite an attempt or strategy; do not reveal a full proof when orientation
   or a hint suffices. Give a complete, polished solution when requested,
   justifying all nontrivial implications.
3. Review a proposed argument at the exact point of uncertainty. Identify what
   works, which inference needs justification, and any missing hypothesis.
   Preserve an essentially correct personal solution rather than replacing it.
4. Compare alternative proofs for clarity, generality, and dependence on
   established results. Prefer economical arguments using available theorems.
5. Extract reusable techniques, obstructions, sharp hypotheses, counterexamples,
   or connections.

Routine solved exercises may remain in the conversation. Substantial solutions
can live in a subject's `exercises/` area; integrate reusable conclusions into
the relevant concept chapter. For specifically requested exercise sets, favor
few problems immediately after short sections, with increasing difficulty and
no unnecessary repetition.

### Decide what to record

Chat and py notebooks are learning workspaces; the tex/pdf notebook is the
curated reference. The following selection rules govern consolidation into
the tex notebook, not what may be explored in a py notebook.
Record definitions and essential results, reconstructible proofs, non-obvious
mechanisms, important questions and their resolutions, useful alternative
arguments and examples, and exercise results worth recovering later.

Omit repeated explanations, conversational detours, routine practice without
lasting insight, motivational filler, duplicate source exposition, and facts
included merely because they appeared on a slide. Never present tentative
claims as established results.

Follow explicit requests to add, revise, remove, show, or hold off on recording.
An explanation alone does not call for an immediate tex-notebook edit: follow
the section-level consolidation workflow or an explicit request. This does not
prevent incremental drafting in an active py notebook as described above.
For the tex notebook, ask whether a passage would help reconstruct the
mathematics months later and adds something absent from the notes.

A typical session is **read → question/attempt → explain/check and explore in
the py notebook → consolidate a small section into the tex notebook →
verify/compile**. A session may stop after understanding one difficult step,
with only a py-notebook draft or no file edit. Consolidate valuable insights
coherently rather than scattering fragmentary additions through the tex notebook.

## Exposition style

**Default: compact, essence-first, reconstructible exposition.** Write for a
mathematically mature learner revisiting the material, not a reader requiring
step-by-step instruction. Include why a topic arises, how it connects to prior
material, and the key mechanism of a result. State precise definitions and
hypotheses; retain decisive proof steps, useful examples and non-examples,
and non-obvious caveats. Omit routine algebra, standard differentiations,
mechanical substitutions, and explanations of familiar results when the
learner can reconstruct them independently. Do not omit substantive logical
justification. Expand a particular difficulty when requested or when it is
essential to recovering the argument. Compress exposition, not mathematical
substance. This is the default across subjects, not just revision.

These exposition requirements apply to the tex/pdf notebook. Py notebooks
remain free-form learning and drafting spaces, while maintaining mathematical
honesty and distinguishing conjectures, experiments, and proofs.

Use the established topology notes and the exposition of Dexter Chua and
Munkres as the default prose models for every subject, as well as retaining
the shared LaTeX formatting. Dexter's pinned
[Analysis I source](https://github.com/ec1971/cam-notes/blob/0c1046b9244d84f65df513b14f22d26c51fd78b5/IA_L/analysis_i.tex)
is a concrete reference for the intended style.

For concrete exposition references, consult the
[writing samples](writing-samples.md). Jingchao Liu's chosen reference is `vanishing-ae`
(Theorem 11.3): compact exposition that explicitly identifies the established
results being appealed to. The guide reproduces this sample and includes adapted Dexter Chua examples:
`dexter-monotone`, `dexter-absolute-convergence`, and `dexter-mean-value`.
Add samples as Jingchao Liu supplies or requests them, and refine the
references and descriptions with his feedback. Match the relevant
reasoning rather than the sample's length; retain difficult mechanisms and
the justification that a construction establishes the claim. Explicit requests
about detail take precedence over any sample.

- Write a connected mathematical narrative: precise statements, direct proofs,
  well-chosen examples, and short explanations of the ideas behind them.
  Lead reductions and arguments with their purpose or conclusion, then give
  the reasoning in its natural logical order.
- Let definitions, results, proofs, examples, and remarks provide the main
  structure. Use ordinary prose for transitions. Add paragraph headings or
  named proof steps only when they clarify a substantial argument; avoid
  fragmenting the exposition into repeated strategy previews, running
  commentary, or summaries of what the preceding equations already establish.
- Preserve the details needed to reconstruct a proof, including motivations,
  nontrivial intermediate calculations, the role of hypotheses, and useful intuitions.
  Compactness means removing redundant phrasing, not compressing away the
  mathematical mechanism. When revising learner-added motivation, integrate
  it into the proof's main argument, combine duplicate explanations, and
  compress routine calculations while preserving the information. Explain
  why a construction is chosen as well as why it works; avoid annotating
  every algebraic step. A natural conversational sentence or question is
  welcome when it serves the argument; do not impose a uniformly formal tone.
- Treat handwritten notes, screenshots, drafts, and discussion as sources of
  mathematical content, not as prose templates. Retain their specific insights,
  questions, examples, alternative arguments, and caveats, while integrating
  them into the established exposition. Do not drop information merely to
  match a reference's brevity or turn a tentative idea into an established fact.
- Keep this style consistent across additions and revisions unless Jingchao Liu
  explicitly requests a departure. A request to incorporate handwritten notes
  does not by itself request a change of style.

## Applying the workflow by subject

- **Differential Equations:** denote the exact perturbation by $\varepsilon$ and the solution of its linearized equation by $\tilde{\varepsilon}$ (including vector-valued and discrete perturbations where appropriate). Use this convention consistently in subsequent chapters, with matching initial data; distinguish the exact equation from the linearized approximation.

- **Topology and Analysis on Manifolds:** build foundations incrementally,
  following the text closely. Preserve exact statements, theorem dependencies,
  proofs, and reasoning exposed by exercises. Use the Analysis numbering and
  label conventions below.
- **Cornell ML:** use the professor's notes for baseline coverage. Add concise
  derivations and insights where needed without rewriting adequate explanations.
- **Toronto deep learning:** retain essential definitions, equations, losses,
  and derivations compactly and systematically. Explain important hidden steps
  without repetitive motivation. Course notes may later be synthesized into
  the broader concept-based AI reference.

These apply one standard of rigor. Keep authoritative general results in their
natural subject, using concise references or local recaps in applied notes.

## Repository conventions

Start with topology. Add subjects when requested. Use the shared preamble and
one root-level subject document per PDF.
Mark unresolved mathematics with `\todo{...}` rather than asserting a result.
Never invent exercise numbers, source attributions, or completed review history.
Distinguish illustrative content from the owner's demonstrated knowledge.

Keep one knowledge base with separate subject PDFs and concept-based chapters.
Use broad subject directories (for example, `analysis/`), with shared styling
in `preamble.tex`. Cross-subject references should name the subject and concept
in plain text; include short local recaps only when needed. Prefix new analysis
labels with `ana:` to keep future combined compilation possible. Reuse chapter
sources if a master PDF is requested later; do not add that build now.

Use our own organization and indexing for course-based notes, including
Cambridge lecture-note revisions. Do not copy the lecturer's definition,
lemma, proposition, theorem, or example numbers into statement titles or
labels (e.g., `Definition 1` or `Example 7` from Naylor). Use descriptive
names and local references instead; follow the repository's own numbering
conventions where applicable. This does not change the source numbering of
example-sheet or exam questions when identifying those questions.

Textbook-based study is the exception: when working through a textbook such
as Zorich or Munkres, preserve the textbook's actual result numbering and
add corresponding reference labels when available. Never invent source
numbers. Unnumbered or supplementary results can be referred to by name.

In Analysis, identify results by their Munkres theorem, lemma, or corollary
numbers, not by the surrounding section numbers. Label a result with a known
book number using `\munkreslabel{12.2}{ana:thm:fubini}` and refer to it with
`Theorem~\ref{ana:thm:fubini}`. The upstream statement environments are
unnumbered, so a bare `\label` would inherit the last section number.
Refer to results without an established book number by name; never invent one.

Match Dexter Chua's Analysis I formatting. Preserve the unmodified header in
`vendor/cam-notes/header.tex`, A4 article defaults, and upstream environments
(`defi`, `thm`, `prop`, `lemma`, `cor`, `eg`, `remark`). Put personal helpers
and accurate metadata in `preamble.tex`. Retain the reference's default A4
article margins and 10-point Computer Modern; do not add a geometry override
or enlarge the text area. Do not override fonts, statement styles, running
headers, or section page breaks.

Follow textbook notation when practical (e.g., use `t` in the partial-derivative
limit). Assume readers know Einstein summation: use repeated-index notation
without routinely explaining the summation convention.

Build changed subjects with `make <subject>` when a TeX distribution is present.
Do not commit generated PDFs or auxiliary files. Avoid adding infrastructure
that makes everyday studying harder.

## Editing and synchronization

Repository: [`ec1971/math-notes`](https://github.com/ec1971/math-notes).

1. Read the latest relevant files before editing; do not rely on stale copies
   or assume that an earlier suggestion was implemented.
2. Locate the right section and preserve existing material, formatting, and
   intervening edits. Make the smallest coherent revision rather than adding
   a second, overlapping explanation. Update labels, references, chapter entry
   points, and related remarks as needed.
3. Check hypotheses, notation, calculations, source numbering, links, and
   cross-references. Build changed subjects as specified above; explicitly
   report when compilation has not been verified.
4. Always commit after requested tex/PDF-notebook edits and the relevant
   verification/build. Commit the source changes, not generated PDFs or
   auxiliary files. Include related py-notebook progress in the same commit
   when appropriate. Py-only learning edits do not require a separate commit;
   they may remain in the working tree until the next tex/PDF update.
   Commit requested repository-instruction changes as well. Always push
   commits to the existing remote branch (normally `main`) after committing;
   the owner has authorized this without further confirmation. Py-only edits
   still do not require a commit, but any commit made must also be pushed.
   Preserve unrelated concurrent edits and never force-push. Report any push
   failure; do not describe unpushed work as synchronized.
5. Briefly report what changed, where, and any unresolved issue. Link to the
   updated file or commit when helpful.

Success means the learner understands the argument independently and the
repository preserves the essential mathematics without becoming a transcript.
