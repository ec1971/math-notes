# Writing samples

Writing references for Jingchao Liu's notes. Theorem 11.3 below was selected
by Jingchao Liu; the Dexter Chua passages were selected by the assistant at
his request as further examples of an exposition style he likes. Refine the
selection with his feedback.

## vanishing-ae

[Analysis: Theorem 11.3, Vanishing outside a measure-zero set](analysis/chapters/integration/03-integrability-and-discontinuities.tex#L274-L329).
The theorem and proof are reproduced below, with LaTeX references resolved
for reading in Markdown.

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

**Theorem 11.3 (Vanishing outside a measure-zero set).**
Let $f:Q\to\mathbb R$ be Riemann integrable on a rectangle
$Q\subseteq\mathbb R^n$.

(a) If $f=0$ except on a set of measure zero, then
$\int_Q f=0$.

(b) If $f\ge0$ and $\int_Q f=0$, then
$f=0$ except on a set of measure zero.

**Proof.**
If $v(Q)=0$, both conclusions are immediate, since $Q$ itself
has measure zero. Suppose $v(Q)>0$.

*(a) Vanishing off a measure-zero set forces a zero integral.*
Let $E$ have measure zero and suppose $f=0$ on $Q\setminus E$.
Every partition cell $R$ has positive volume and thus cannot be
contained in $E$: otherwise $R$ would have measure zero by the
subset property (Theorem 11.1(a)),
contrary to the positive-volume rectangle property (part (d)).
Hence $f$ vanishes at some point of every $R$, so

$$
m_R(f)\le0\le M_R(f),\qquad
L(f,P)\le0\le U(f,P)
$$

for every partition $P$. Since $f$ is integrable, its integral is $0$.

*(b) A nonnegative integrable function with zero integral
vanishes at every continuity point.*
Suppose $f$ is continuous at $a\in Q$ but $f(a)>0$.
Continuity gives a neighborhood of $a$ on which
$f(x)>f(a)/2>0$. Choose a nondegenerate rectangle
$R\subseteq Q$ inside that neighborhood and a partition $P$
having $R$ as a cell. Since $f\ge0$ elsewhere,

$$
0=\int_Q f\ge L(f,P)
\ge m_R(f)v(R)\ge\frac{f(a)}2v(R)>0,
$$

a contradiction. Thus

$$
f\text{ continuous at }a\ \Longrightarrow\ f(a)=0.
$$

Taking the contrapositive, $f(a)\ne0$ implies that $f$ is
discontinuous at $a$. If

$$
E=\{a\in Q:f(a)\ne0\},\qquad
D=\{a\in Q:f\text{ is discontinuous at }a\},
$$

then $E\subseteq D$. By Lebesgue's criterion
(Theorem 11.2), $D$ has measure zero;
by the subset property
(Theorem 11.1(a)), so does $E$.
Therefore $f$ vanishes except on a set of measure zero.
∎

## Dexter Chua: Analysis I

These passages use the pinned source already referenced in `AGENTS.md`.
The statements and proofs below are adapted transcriptions: the mathematical
arguments and their order are retained, while the prose is paraphrased.
The mean-value diagram is omitted. Source links retain the original wording
for comparison. Commentary about style is separate from each sample.

### dexter-monotone

[Least upper bound property implies the monotone-sequences property](https://github.com/ec1971/cam-notes/blob/0c1046b9244d84f65df513b14f22d26c51fd78b5/IA_L/analysis_i.tex#L329-L337).

The proof chooses the supremum as the candidate limit and says what remains
to prove. It then identifies why a term lies within epsilon of that supremum
and why monotonicity keeps every subsequent term there. One inequality chain
contains the mechanism; there is no separate recap.

Use as a reference for compact epsilon arguments: explain the choice and
which property makes it work, then let the calculation carry the proof.

**Adapted sample.**

**Lemma.** The least upper bound property ensures convergence of every
increasing sequence with an upper bound.

**Proof.** Consider such a sequence $(a_n)$. Its terms form a nonempty bounded
set, so the least upper bound property supplies
$s=\sup\{a_n:n\in\mathbb N\}$. We claim that $a_n\to s$.

Given $\varepsilon>0$, the definition of supremum supplies an index $N$ with
$a_N>s-\varepsilon$. Monotonicity now gives, whenever $n\ge N$,

$$
s-\varepsilon<a_N\le a_n\le s.
$$

Consequently $|a_n-s|<\varepsilon$, which proves the claim. ∎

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

**Adapted sample.**

**Lemma.** If $\sum a_n$ converges absolutely, its partial sums converge.

**Proof.** Write

$$
S_N=\sum_{n=1}^N a_n,\qquad T_N=\sum_{n=1}^N|a_n|.
$$

We seek convergence without having a candidate limit. The monotone-sequence
argument is unavailable in general for $(S_N)$, so we instead test the
Cauchy condition. For indices $p>q$,

$$
|S_p-S_q|
=\left|\sum_{n=q+1}^p a_n\right|
\le\sum_{n=q+1}^p|a_n|
=T_p-T_q.
$$

Convergence of $(T_N)$ makes its tails arbitrarily small: for each
$\varepsilon>0$, a sufficiently large $N$ ensures $T_p-T_q<\varepsilon$
whenever $p>q\ge N$. The same estimate holds for $|S_p-S_q|$.
Thus $(S_N)$ is Cauchy. ∎

*Editorial note:* As in the source, the final appeal to completeness is
implicit here. In Jingchao Liu's notes, name the Cauchy convergence criterion
when concluding that the series converges.

### dexter-mean-value

[Mean value theorem: statement, geometric explanation, and proof](https://github.com/ec1971/cam-notes/blob/0c1046b9244d84f65df513b14f22d26c51fd78b5/IA_L/analysis_i.tex#L1485-L1519).
The geometric explanation preceding the proof is included in the adaptation.

The geometric explanation motivates subtracting the secant-line slope.
The proof defines the resulting function, checks equality of its endpoint
values, explicitly invokes Rolle's theorem, and translates the conclusion
back to the original derivative. Both the reason for the construction and
the calculation that makes the theorem applicable are visible.

Use as a reference for a short intuitive explanation followed by a direct
formal proof. Preserve the applicability check rather than jumping from the
auxiliary function straight to the answer.

**Adapted sample.**

**Mean value theorem.** Suppose $a<b$, and $f:[a,b]\to\mathbb R$ is
continuous, with a derivative at each point of $(a,b)$. At some $x\in(a,b)$,

$$
f'(x)=\frac{f(b)-f(a)}{b-a}.
$$

The quotient is the secant slope. To bring Rolle's theorem into play, we
want to make the endpoint heights equal. A geometric rotation need not
preserve the graph of a function; subtracting the secant slope instead
shears the graph and keeps it a function.

**Proof.** Put

$$
g(x)=f(x)-\frac{f(b)-f(a)}{b-a}x.
$$

The endpoint difference is

$$
g(b)-g(a)
=f(b)-f(a)-\frac{f(b)-f(a)}{b-a}(b-a)=0.
$$

Rolle's theorem therefore provides $x\in(a,b)$ with $g'(x)=0$. At this point,

$$
f'(x)=\frac{f(b)-f(a)}{b-a},
$$

which is the required equality. ∎
