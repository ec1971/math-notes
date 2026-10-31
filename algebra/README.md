# Algebra: group actions study companion

Reading text by **Dexter Chua**, based on lectures by **J. Goedecke**.
Exercise companion curated for **Jingchao Liu**.

The Algebra document now starts with group actions, following the supplied
`groups.tex` rather than Artin. Build with `make algebra`; read
[`build/main.pdf`](build/main.pdf). Read one unit and attempt its two exercises
before continuing. Solutions and substantial hints are intentionally withheld.
Bring an attempt back for discussion; supplementary reading should address an
identified gap rather than become a second assigned course.

## Reading and checkpoint map

These are insertion anchors in the supplied source, not page-number estimates.
Each checkpoint is compiled immediately after its reading unit. The added
subsubsections split the long existing subsections without changing their text.

| Unit | Reading ends after | What the checkpoint tests | Problems |
| --- | --- | --- | --- |
| 1. Actions and faithfulness | Definition of faithful action | Composition order; distinguishing group elements versus moving every point | 1–2 |
| 2. Orbits and stabilizers | Proof that orbits partition the set | Group elements versus points; finite and infinite examples | 3–4 |
| 3. Orbit–stabilizer | The three examples following the theorem | Acting on subsets; counting fixed-point incidences | 5–6 |
| 4. Regular and coset actions | Paragraph following the left coset action proof | Representative independence; kernel versus stabilizer; finite index | 7–8 |
| 5. Conjugation of elements | Proof that normal subgroups are unions of conjugacy classes | Concrete centralizers and classes; a structural counting argument | 9–10 |
| 6. Conjugation of subgroups | Lemma on conjugate point stabilizers | Normalizer versus centralizer; reconstructing omitted arguments | 11–12 |
| 7. Applications | Proof of the simple-group index bound | Choosing an action; interpreting an equality case | 13–14 |
| 8. Cauchy's theorem | End of its proof | Prime-power orbits; extracting a stronger counting conclusion | 15–16 |

The assumed background is stated in `main.tex`. No checkpoint requires Sylow
theory, the later classification of conjugacy classes in symmetric or alternating
groups, or Burnside's counting theorem. Problem 6 asks for a fixed-point counting
identity as a new consequence of orbit–stabilizer, rather than assuming that
theorem. Problem 14 uses an abstract simple group of given order, so it does not
assume the later proof that `A_5` is simple. Problem 16 counts all order-`p`
subgroups; these need not be Sylow subgroups.

## Files and source preservation

- [`main.tex`](main.tex) is the only Algebra PDF root.
- [`chapters/01-group-actions.tex`](chapters/01-group-actions.tex) interleaves
  readings and checkpoints, and supplies the added headings and semantic labels.
- `readings/dexter-groups/` contains eight consecutive, unedited fragments of
  the supplied chapter. Concatenating them in filename order reproduces the
  chapter exactly, including its original headings, notation, and typographical
  errors. There are no omitted examples or proofs.
- `exercises/group-actions/` contains the separate checkpoints, source citations,
  and clearly marked editorial reading notes. Revise these without changing
  the reading baseline. Any later personal rewriting can be identified explicitly.

The supplied file matches the group-actions chapter at the
[requested pinned source](https://github.com/ec1971/cam-notes/blob/0c1046b9244d84f65df513b14f22d26c51fd78b5/IA_M/groups.tex#L1188-L1495).
Its chapter occupies source lines 1188–1495. The original author's attribution
is retained; the imported material is not presented as Jingchao Liu's writing.
No new license is assigned to it.

For checking preservation, the SHA-256 of the supplied `groups.tex` is
`c24e3bec3de2704e4129dc4aeffda172486ebd300e594a8541d5d1dae2ec42a2`.
The SHA-256 of the concatenated chapter fragments is
`838194547110df9aa7a63532adb42d7fdc4c6ec1b67ac81ef6184a81a1bfb203`.

## Exercise sources and adaptations

Each exercise has its source beside it in the PDF. The selection follows
[`EXERCISE_COMPANION_GUIDELINES.md`](../EXERCISE_COMPANION_GUIDELINES.md).

- Daniel Bump, *Group Theory*, [Section 1.5, Exercise 1.5.3](https://sporadic.stanford.edu/bump/group/gr1_5.html):
  the inverse in right translation. The exact criterion without the inverse is added.
- Thomas W. Judson, *Abstract Algebra: Theory and Applications*,
  [14.5, Exercises 2(b), 3(b), 4, 20, and 24](https://math.libretexts.org/@go/page/81145):
  permutation and rotation actions, faithfulness, and fixed-point counting.
  Statements were checked against the
  [author's source](https://github.com/twjudson/aata/blob/master/src/actions.xml)
  and the published exercise page. Adaptations are identified beside the problems.
  The published page identifies its license as
  [GNU FDL 1.3](https://www.gnu.org/licenses/fdl-1.3.html).
- Kansas State University,
  [*Exercise Batch 7*, Problems 3 and 5](https://www.math.ksu.edu/~dbski/abstract/hw7.pdf):
  coset and subset actions. The source gives these as numbered action problems;
  no unverified Fraleigh exercise numbers are assigned here.
- Kansas State University,
  [*Exercise Batch 3: Group Actions*, Problems 3 and 4](https://www.math.ksu.edu/~dbski/higher/hw3.pdf):
  finite-index normal subgroups and average fixed points. An index bound is added
  to the former and nonemptiness made explicit in the latter.
- Julia Goedecke, Cambridge IA Groups, Michaelmas 2014,
  [Sheet 3, Problems 5, 6, 7, 9 (first assertion), and 10 (final part)](https://dec41.user.srcf.net/notes/IA_M/groups_eg.pdf#page=7):
  conjugacy, prism symmetries, stabilizers, centers, and subgroup index.
  The combined PDF's seventh page is Sheet 3. Omitted and added parts are
  specified in each checkpoint.
- Original supplements: the normalizer's omitted maximality argument and its
  distinction from a centralizer; the count of prime-order subgroups implicit
  in Cauchy's proof. These target specific gaps in the reading and are not
  attributed to an external exercise source.

The problems have been independently solved during preparation, including the
infinite-group case in Problem 8 and the equality case in Problem 14.
This records verification of the companion, not completed exercise work by
Jingchao Liu. The solutions are not included in the repository or PDF.

For later synthesis, reserve Sheet 3 Problems 2 and 8, the remaining parts of
Problems 5 and 9, and the full `A_5` problem until their extra work is appropriate.
In particular, the last task should wait for the later conjugacy analysis.

## Reading notes about the supplied text

The compiled additions flag four points without altering the source:

1. `K` in the kernel paragraph means `ker φ`. The cube's face-axis kernel
   contains the three face-axis half-turns, not every half-turn of the cube.
2. `stab(X)` at the end of the stabilizer subgroup proof should be `stab(x)`.
3. The simple-group argument acts on the **set of cosets**, and its `φ` and
   `ϕ` denote the same homomorphism.
4. A constant fixed tuple in Cauchy's proof has an entry of order `p` only
   if that entry is not the identity.

In the motivation for orbit–stabilizer, “the same orbit” should be understood
as “the same point in the orbit.” The correspondence is between cosets and
points of one orbit.
