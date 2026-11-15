# Writing samples

An initial, revisable selection from Jingchao Liu's topology and analysis
notes. These are references for particular exposition choices, not a blanket
endorsement of every passage in the surrounding chapters. The same standard
of rigor applies at every level.

## Quick reference

Use **brief**, **standard**, or **expanded** to describe the amount of explanation,
and a sample name when a more precise reference helps. For example:
“Use `closed-subspace` for the setup, but `local-injectivity` detail at the
estimate.” The names below should stay stable as the selection evolves.

| Level | Sample name | What it illustrates |
| --- | --- | --- |
| Brief | [closed-map](#closed-map) | A direct chain of established results |
| Brief | [integral-monotonicity](#integral-monotonicity) | Passing a pointwise comparison through definitions |
| Standard | [closed-subspace](#closed-subspace) | A construction, its purpose, and why it yields the claim |
| Standard | [tube-lemma](#tube-lemma) | A compact proof with an explicit check of the crucial containment |
| Standard | [continuous-integrability](#continuous-integrability) | A local estimate summed into a global bound |
| Expanded | [local-injectivity](#local-injectivity) | Motivation, error control, and a subtle theorem application |

Choose detail locally. An otherwise brief proof may need an expanded paragraph
at its difficult step. Conversely, a difficult theorem need not have lengthy
setup or routine algebra. These levels describe exposition, not mathematical
difficulty or the learner's demonstrated understanding.

## Brief

Use when the relevant definitions and dependencies are already established,
and the implication itself is straightforward.

### closed-map

[Topology: continuous compact-to-Hausdorff maps are closed](topology/chapters/11-compactness.tex#L503-L512).
Read the statement and proof only.

The proof starts with an arbitrary closed set and follows one chain:
closed in a compact space → compact → compact image → closed in a Hausdorff
space. Each dependency is identified, and the chain directly verifies the
definition of a closed map. There is no need to reprove those dependencies or
add a separate explanation repeating the chain.

### integral-monotonicity

[Analysis: monotonicity of integrals](analysis/chapters/integration/01-integral-over-a-rectangle.tex#L573-L594).
Read the statement and proof only.

The phrase “for every partition” makes the quantifier visible; comparison of
the sums followed by suprema and infima completes the argument. This is a
model for concise use of familiar definitions, provided the order properties
of suprema and infima are understood.

## Standard

Use when a construction or estimate needs explaining, but its routine
ingredients can remain compact. Preserve both the mechanism and the final
link from the construction to the claimed conclusion.

### closed-subspace

[Topology: closed subspaces of compact spaces, Munkres 26.2](topology/chapters/11-compactness.tex#L241-L258).
Read the statement and proof; the following “Why the proof works” remark is
outside this sample.

Adding the open complement makes compactness of the ambient space applicable.
The proof also explains why discarding that added set leaves a cover of the
subspace. That last justification is essential: obtaining a finite cover of
the ambient space is an intermediate construction, and the proof must still
recover the required finite subcover of the original cover.

This is a useful reference when shortening a proof: retain the reason the
construction works inside the argument, without repeating it in a remark.

### tube-lemma

[Topology: the tube lemma, Munkres 26.8](topology/chapters/11-compactness.tex#L595-L622).
Read the statement and proof, ending before the diagram.

The proof chooses product neighborhoods, takes a finite cover in one factor,
and intersects the corresponding neighborhoods in the other. It then checks
the containment using an arbitrary point of the proposed tube. This short
pointwise check explains exactly how the intersection and cover cooperate;
“the construction gives a tube” would hide the key step.

The diagram following the proof is an optional aid. Its presence is not a
requirement for arguments written at this level.

### continuous-integrability

[Analysis: continuous functions are integrable](analysis/chapters/integration/01-integral-over-a-rectangle.tex#L596-L619).
Read the statement and proof only.

The proof handles zero volume separately, chooses a common oscillation bound
using uniform continuity, and displays the sum that turns local control into
the required global estimate. The identity summing the cell volumes is
explicit, and the final sentence invokes the criterion that establishes
integrability.

Use this as a reference for the estimate's structure: many cells cause no
loss because their volumes sum to the fixed volume of the domain. If choosing
the partition or invoking the concluding criterion is the learner's point of
uncertainty, expand that step rather than treating this sample's brevity as a
limit on explanation.

## Expanded

Use where a hidden distinction, quantitative choice, or theorem application
would otherwise make the argument hard to reconstruct. Spend the extra words
on that difficulty; routine consequences can still be brief.

### local-injectivity

[Analysis: quantitative local injectivity, Munkres 8.1](analysis/chapters/04-inverse-function-theorem.tex#L94-L203).
Read the statement, the short explanation preceding the proof, and the proof.
The following “Mechanism of the proof” remark is outside this sample.

The proof first obtains separation from the invertible linear part and
reserves half of that bound to absorb the nonlinear error. Introducing the
remainder therefore has an explicit purpose. It distinguishes a remainder
estimate based at one point from the needed estimate between any two nearby
points, then explains how continuity of the derivative and convexity supply
that control.

In particular, the componentwise mean-value argument keeps the intermediate
points distinct; it does not assume a vector-valued mean-value equality.
The final reverse-triangle estimate shows how the two bounds combine, and
injectivity follows in one sentence. These are the reasons for the additional
detail, rather than the proof's length itself.

## Refining the selection

When a passage feels too terse or too verbose in actual use, record the
specific step and adjust its entry or choose a better sample. Preserve the
short names where practical, so requests can continue to refer to them.
Add samples only when they illustrate a distinct writing choice.

Links point to the live sources. The named result and passage boundaries
identify each sample if line numbers move. No source proof is frozen or
exempt from later mathematical or editorial revision.
