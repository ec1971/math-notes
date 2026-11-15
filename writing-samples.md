# Writing samples

Writing references for Jingchao Liu's notes. Theorem 11.3 below was selected
by Jingchao Liu; the Dexter Chua passages were selected by the assistant at
his request as further examples of an exposition style he likes. Refine the
selection with his feedback.

## vanishing-ae

[Analysis: Theorem 11.3, Vanishing outside a measure-zero set](analysis/chapters/integration/03-integrability-and-discontinuities.tex#L274-L329).
The sample is the theorem and its proof, ending before the following remark.

Jingchao Liu's preference: compact, while explicitly calling out what the
argument appeals to. This is a preferred model for the notes.

In particular, the proof names the subset and positive-volume rectangle
properties when ruling out a partition cell contained in the exceptional set.
It also identifies Lebesgue's criterion and the subset property when concluding
that the nonzero set has measure zero. The key implications and calculations
remain visible without re-proving the results invoked.

Use this balance when editing: keep routine reasoning compact, name the
established results being used, and retain the details that connect the
construction or estimate to the conclusion. Expand locally when a step needs
more explanation.

The short name `vanishing-ae` provides an easy reference. The link points to
the live source; use the theorem title and proof boundaries if line numbers
move.

## Dexter Chua: Analysis I

These passages use the pinned source already referenced in `AGENTS.md`.
Follow the linked statements and proofs; the descriptions identify particular
writing choices to emulate, rather than prescribing a fixed proof length.

### dexter-monotone

[Least upper bound property implies the monotone-sequences property](https://github.com/ec1971/cam-notes/blob/0c1046b9244d84f65df513b14f22d26c51fd78b5/IA_L/analysis_i.tex#L329-L337).

The proof chooses the supremum as the candidate limit and says what remains
to prove. It then identifies why a term lies within epsilon of that supremum
and why monotonicity keeps every subsequent term there. One inequality chain
contains the mechanism; there is no separate recap.

Use as a reference for compact epsilon arguments: explain the choice and
which property makes it work, then let the calculation carry the proof.

### dexter-absolute-convergence

[Absolute convergence implies convergence](https://github.com/ec1971/cam-notes/blob/0c1046b9244d84f65df513b14f22d26c51fd78b5/IA_L/analysis_i.tex#L715-L729).

After introducing the two partial sums, the proof briefly explains why the
Cauchy approach is useful: convergence is sought without knowing the limit,
and monotonicity is unavailable in general. The tail comparison then does
the work. This is motivation integrated into the proof at the point of choice,
followed immediately by the argument it motivates.

Use as a reference when the choice of method is worth preserving. In our
notes, also name the final Cauchy convergence criterion when invoking it;
Dexter leaves that concluding application implicit here, while `vanishing-ae`
illustrates Jingchao Liu's preference for making such dependencies explicit.

### dexter-mean-value

[Mean value theorem: statement, geometric explanation, and proof](https://github.com/ec1971/cam-notes/blob/0c1046b9244d84f65df513b14f22d26c51fd78b5/IA_L/analysis_i.tex#L1485-L1519).
The short explanation immediately before the proof is part of this sample;
the accompanying diagram is optional as a writing reference.

The geometric explanation motivates subtracting the secant-line slope.
The proof defines the resulting function, checks equality of its endpoint
values, explicitly invokes Rolle's theorem, and translates the conclusion
back to the original derivative. Both the reason for the construction and
the calculation that makes the theorem applicable are visible.

Use as a reference for a short intuitive explanation followed by a direct
formal proof. Preserve the applicability check rather than jumping from the
auxiliary function straight to the answer.
