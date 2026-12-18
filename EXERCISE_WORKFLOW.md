# Example-sheet exercise workflow

This is the default protocol when working through Cambridge example sheets or other assigned mathematics exercises. It supplements [AGENTS.md](AGENTS.md) and the broader study workflow. The learner controls both the mathematical attempt and when assistance is given.

## Standing references

- Use **the learner's latest TeX/PDF notes in `math-notes`** as the record of material actually developed and insights to preserve. These notes are deliberately built incrementally, not a wholesale copy of the lecture notes.
- Consult **[Zixuan Zhang's Cambridge notes](https://academic.micfong.space/)** as the preferred supplementary reference across subjects, with **[Dexter Chua's pinned notes](https://github.com/ec1971/cam-notes/tree/0c1046b9244d84f65df513b14f22d26c51fd78b5)** as a fallback where Zhang's coverage is unavailable, as needed for definitions, notation, theorem statements, and proof techniques that have not yet been developed in the learner's notes. Check the relevant source section rather than assuming its contents.
- Read the **actual exercise statement** from the supplied example sheet. Preserve its hypotheses, numbering, notation, and intended scope. If a referenced source or specific exercise is unavailable, say so rather than claiming to have checked it.
- When the references differ, explain the difference and choose an approach consistent with the exercise and the learner's established notes. Do not assume either contains everything needed.

For revision-specific source choices, feedback on proof writing, and examples of
concise exposition, see [REVISION_WORKFLOW.md](REVISION_WORKFLOW.md).

## Attempt-first interaction

1. **Let the learner begin.** Unless specifically asked, do not start with hints, candidate theorems, an outline, or a worked solution. A question number or exercise statement alone is not authorization to solve it.
2. **Respond only to the requested level of help.** When asked for a hint, offer the smallest useful next idea, then stop. When asked to check reasoning, examine the supplied argument; when asked for a full proof, provide one.
3. **Check the learner's own reasoning.** State which claims follow and where the first unjustified or incorrect step occurs. Identify the precise missing hypothesis, implication, or calculation. Preserve valid approaches and do not switch to a textbook solution simply because it is more familiar.
4. **Keep hints incremental.** Reveal one conceptual step at a time. Do not disclose the remaining proof, hidden intermediate steps, or the answer unless requested. If the learner resumes the attempt, return control immediately.
5. **Calibrate rigor.** Distinguish a valid idea from a complete proof. Make sure the final argument justifies nontrivial steps, uses the hypotheses correctly, and rests on results actually available in the referenced material.
6. **Model polished writing without imposing it.** Understanding remains the first priority; informal scratch work is welcome. Distinguish necessary mathematical corrections from optional improvements in precision and exposition. Offer concise improved wording when useful; give a complete polished proof on request, preserving the learner's argument and source notation. Explain alternatives when invited or when a meaningful comparison helps.

## After an exercise or sheet

- At a natural stopping point, briefly identify any **reusable mathematical insight**: a useful lemma, a technique, a counterexample, an easily missed hypothesis, or a connection to existing notes.
- Track revisit decisions in the shared Part IA `part-ia-problem-solving/` TeX document at **example-sheet level only**. Use the overall impression of a sheet to decide whether to redo it, redo it only if time permits, or not redo it. Do not mark individual problems or maintain per-question revisit reasons or attempt logs. Reconstruct solutions independently from the original sheet. The current course-wide defaults are to redo all Differential Equations and Numbers and Sets sheets, and redo Vectors and Matrices and Groups sheets only if time permits. Record sheet-specific exceptions only when the learner agrees to change the plan.
- Keep selected quick-reference formulas and identities in a compact Formula sheet chapter of the same Part IA Problem Solving Notes, rather than a separate document.
- Collect transferable problem-solving techniques in a single final chapter, *General problem solving techniques*, shared across subjects. Keep subject chapters before this chapter, and identify the source question by subject, sheet and question number when known, without creating an individual revisit entry. Add a brief remark and reference in the theory notes only when it contributes a reusable insight there.
- Keep the theory notes self-contained; avoid commentary on the source unless specifically requested.
- Selection remains deliberate: solving a question does not automatically authorize an edit.
- Once a note change is agreed, follow AGENTS.md repository procedures: inspect the latest files, make the smallest coherent edit, verify/compile when possible, and commit/push the requested change. Explain what was actually updated.

## Short operating rule

**Learner attempts → learner requests a hint/check if needed → assistant responds narrowly → learner continues → assess the sheet as a whole → update its revisit decision if needed; preserve transferable insights separately when useful.**

Independence and mathematical accuracy take precedence over speed or finishing every question.
