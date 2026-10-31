# Exercise companion guidelines

A reusable protocol for curating short, rigorous exercise checkpoints alongside Dexter Chua's Cambridge mathematics lecture notes.

## Purpose

Preserve Dexter's concise mathematical narrative while making reading active. The companion is **not** a replacement textbook, a comprehensive problem bank, or another end-of-topic Cambridge example sheet. It should test understanding soon after a concept is introduced and reveal when supplementary textbook reading is worthwhile.

The intended study cycle is:

**Dexter's notes → short checkpoint → targeted textbook reading if needed → continue.**

## Where to insert checkpoints

Read the actual notes and identify a **short, coherent conceptual unit**: a definition and its first meaningful consequences, a central proposition and its proof, or a technique that will soon be reused.

- Insert the checkpoint immediately after that unit, not mechanically after every page, definition, or theorem.
- Roughly **1–4 pages of dense notes** may be a useful starting point, but mathematical boundaries matter more than page counts.
- State a precise anchor, such as a lecture heading, named result, or “after the proof of …”. Page numbers are secondary and may change between versions.
- Do not rely on results introduced later, unless a question is explicitly marked as exploratory.
- Keep Dexter's source notes unchanged. Store checkpoints separately, indexed by course and insertion anchor; if later integrated into personal LaTeX notes, use semantic labels.

## How many and how difficult?

Default to **2–4 carefully selected exercises** per checkpoint. One can suffice for familiar material; more than four should be exceptional.

Choose problems that require a real mathematical decision or argument, but are approachable with the material just covered. Avoid routine substitutions, restating a theorem verbatim, and artificially elaborate problems. A checkpoint should not become a miniature examination.

Select complementary tasks when useful:

- Reconstruct an essential proof step or omitted lemma.
- Find a counterexample showing why a hypothesis matters.
- Analyze a concrete example that reveals structure.
- Connect two recently introduced ideas.
- Apply a result in a new but accessible setting.

These are options, **not a checklist** that every checkpoint must satisfy. Prefer the smallest set that reveals whether the concept has been absorbed.

## Source and creation policy

**Prefer existing, verifiable problems** from reputable mathematics textbooks, university problem sets, and Cambridge example sheets. Search for problems matching the exact point reached in Dexter's exposition rather than selecting merely by broad topic.

For each selected problem:

1. Verify its actual wording, numbering, and provenance against the source.
2. Check that all prerequisites have appeared already, or disclose any extra prerequisite.
3. Work out or independently verify a valid solution before assigning it.
4. Record an accurate attribution: author/course, chapter or sheet, problem number, and link when available.
5. If shortened or modified, label it **adapted from** and describe any substantive change.

A Cambridge example sheet can supply individual checkpoint problems without assigning the entire sheet. Reserve some multi-topic problems for later synthesis.

**Original exercises are allowed**, but only when suitable sourced problems are unavailable or when a custom question tests a particularly important gap. Label them *original*, verify correctness and difficulty, and avoid contrived filler. Never invent source names, exercise numbers, or links. If a source cannot be checked, say so rather than presenting the attribution as verified.

## Selection workflow

For each prospective checkpoint:

1. Identify the **exact last concept or result covered** in the notes.
2. State one to three learning goals or likely misunderstandings.
3. Gather candidate problems from relevant reliable sources.
4. Screen candidates for prerequisite fit, substance, variety, and redundancy.
5. Select the smallest effective set, ordinarily two to four.
6. Verify each solution privately, including edge cases and assumptions.
7. Present only the problems and their sources initially; **withhold solutions and substantial hints**.

Avoid presenting a problem whose key step depends on material that has not yet been taught without clearly warning the reader.

## Presentation template

```markdown
### Checkpoint: [concept]

**Insert after:** [course, lecture, exact theorem/heading/anchor]
**Purpose:** [one sentence describing what understanding is being tested]

1. **[Problem statement]**
   Source: [verified textbook / course / sheet, exercise number, URL]
2. **[Problem statement]**
   Source: [verified attribution or "Original"]
3. **[Problem statement]**
   Source: [verified attribution or "Adapted from ..."]

[Only essential notation or prerequisite clarification, if needed.]
```

Do not include worked solutions, leading hints, or arbitrary difficulty ratings by default. On request, give hints progressively, preserving the chance to discover the key idea.

## After an attempt

Evaluate the **reasoning**, not merely the final answer. If the solution is sound, continue without requiring extra reading.

If the attempt stalls, diagnose the smallest relevant gap: definition, conceptual interpretation, missing prerequisite, or proof technique. Explain or recommend a **specific short textbook passage**, then return to Dexter's notes. Do not turn every difficulty into a requirement to finish an entire textbook chapter.

Keep track of recurring confusions to inform later selections, without treating the checkpoints as a productivity scorecard.

## Relationship to Cambridge example sheets

The two forms of practice have different roles:

| Short checkpoints | Cambridge example sheets |
| --- | --- |
| Immediately after a small conceptual unit | After several lectures or a larger topic |
| Usually 2–4 focused problems | Often 10–12 cumulative problems |
| Check whether to proceed or consult a reference | Synthesize ideas and provide deeper challenge |
| Regular but lightweight | Occasional and optional |

Avoid inadvertently duplicating a problem already completed, unless repetition is intentional review. Do not consume every strong example-sheet problem in early checkpoints.

## Quality check before publishing

Confirm that the anchor is precise; prerequisites are available; every statement is mathematically correct; problems are nontrivial and varied; sources are verified; solutions have been checked; no later theory is silently assumed; hints are withheld; and the workload is proportional to the section.

## Reusable instruction

> Follow Dexter's notes in order. After each short conceptual unit, curate 2–4 substantive exercises, preferably from verified university problem sets or reputable textbooks. Place them at a precise point in the notes, check prerequisites, vary the mathematical skills tested, and provide accurate sources. Do not give solutions or substantial hints until I attempt them. Use my performance to decide whether I should continue or consult a specific textbook passage. Keep Cambridge example sheets for occasional cumulative practice.
