# Model writing sample

Jingchao Liu selected the [Second-Order Linear Differential Equations chapter](differential-equations/chapters/04-second-order-linear.tex) on 14 December 2026 as the primary model for recording mathematical notes. The approved portion runs from the introduction of linear differential operators through the three cases of complementary functions (distinct real, complex conjugate, and repeated roots). Read the actual chapter before recording substantial new material. This replaces the previous collection of writing samples.

## What to emulate

- **Develop the general theory once.** Introduce notation and the underlying structure before stating computational rules. The chapter derives the characteristic equation from the action of the differential operator on exponentials rather than presenting a formula to memorize.
- **State results cleanly, then prove them.** Use descriptive proposition titles, explicit hypotheses, a clear general conclusion and a direct proof. Name the mathematical facts that justify decisive steps (linearity, injectivity, dimension, Euler's formula).
- **Preserve the learner's elegant arguments.** The distinct-real-root proof evaluates at zero and one; the complex-root proof evaluates at zero and a suitable second point. Retain these elementary arguments rather than substituting a more sophisticated proof merely for brevity.
- **Make important transitions visible.** In the repeated-root proof, show the derivatives, substitution and grouping of terms before recognizing the characteristic polynomial and its derivative. An intermediate calculation earns its place when it makes a mechanism apparent; compress only routine steps.
- **Keep theory and application separate.** The complex exponential-to-real basis conversion belongs in the general discussion, not in each example. A routine example identifies the characteristic roots, substitutes into the established formula and states the result.
- **Separate motivation from verification when useful.** The repeated-root proposition has a short direct proof, followed by the fuller detuning argument explaining how the second solution arises. Retain the fixed initial conditions, the dependence of coefficients on the detuning parameter, and the justification that the remainder vanishes. The learning notebook should preserve this insight even though the exam solution may be much shorter.
- **Connect related techniques selectively.** The difference quotient explaining the factor of x and the connection to Example Sheet 2, Q4 are useful reusable insights. Do not record every conversational observation.

The model is not a rigid template: use definitions, lemmas, theorems, propositions, proofs, examples and remarks as the mathematics requires. Keep connected prose economical, use displayed equations for decisive derivations, and box important final formulas selectively. Expand locally when a conceptual or logical transition would otherwise feel abrupt. The aim is a rigorous learning reference, not a transcript and not a minimal exam answer.

## Reconstructed lecture sample: introducing a proof

This sample is for **lecture walkthroughs**, not for recording permanent notes. The second-order ODE chapter above remains the model for permanent notes. For a proof-heavy block, state the result; make it plausible; translate the notation into a familiar mathematical object; then pause just before the decisive proof move.

### 5.3(d) Multiplicative property — pp. 70–71

**Theorem.** For $n\times n$ matrices $M,N$,

$$
\boxed{\det(MN)=\det M\det N.}
$$

The result itself is probably familiar. What is worth studying here is how it emerges from the properties of alternating forms.

#### Motivation

Geometrically, the result is natural. Over $\mathbb R^n$, the determinant represents the signed volume scaling factor of a linear transformation.

Applying $N$ followed by $M$ scales signed volume first by $\det N$, then by $\det M$.

But how do we establish this algebraically, including over $\mathbb C^n$?

#### The key lemma

Naylor introduces the identity

$$
\boxed{\varepsilon_{i_1\cdots i_n} M_{i_1a_1}\cdots M_{i_na_n}
 =(\det M)\varepsilon_{a_1\cdots a_n}.}
$$

At first sight, the index notation makes this look more complicated than it really is.

Recall that

$$
\det M = \varepsilon_{i_1\cdots i_n} M_{i_1 1}\cdots M_{i_n n}.
$$

In the lemma, instead of taking columns $1,\ldots,n$ in their natural order, we take columns $a_1,\ldots,a_n$.

Writing $\mathbf C_a=M\mathbf e_a$, the lemma is simply

$$
\boxed{[\mathbf C_{a_1},\ldots,\mathbf C_{a_n}]
 = \varepsilon_{a_1\cdots a_n}[\mathbf C_1,\ldots,\mathbf C_n].}
$$

This formulation should look much more familiar.

**Can you see how to prove the lemma by considering two cases: when the indices** $a_1,\ldots,a_n$ **are distinct, and when some of them coincide?**

*Source: [Daniel Naylor, Vectors and Matrices, §5.3(d), pp. 70–71](https://danielnaylor.uk/notes/IA/Michaelmas/VM/lecture1.pdf#page=70).*
