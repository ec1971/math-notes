#!/usr/bin/env python3
"""Refresh the offline Git evidence embedded in LEARNING_ROADMAP.html.

Run from any directory: python3 scripts/update-roadmap-progress.py
Milestones are editorial summaries checked against the cited diffs. Add reviewed
entries here as the notes develop; this does not infer mastery from commits.
The recent-history list is refreshed automatically from changes to note chapters.
"""
import datetime as dt
import json
from pathlib import Path
import re
import subprocess
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'LEARNING_ROADMAP.html'
ZONE = ZoneInfo('America/New_York')
REPOSITORY = 'https://github.com/ec1971/math-notes'
# Editorial coverage; advance only after reviewing the milestone catalog.
REVIEWED_THROUGH = '2026-10-21'
# track, title, editorial description, evidence commits
MILESTONES = [
 ('putnam', 'A first argument worth keeping', 'Problem 1’s radical argument was written out with observations about reducing a sum to a familiar irrationality obstruction.', ['ee5a0f0']),
 ('topology', 'Connectedness gets a working foundation', 'Definitions, separation arguments, and preservation under unions, closure, continuous images, and finite products were assembled into personal notes.', ['f04b66b']),
 ('putnam', 'Contradiction arguments become reusable ideas', 'The notes on Problems 1 and 2 were expanded, preserving both the arguments and observations about how to find them.', ['343dcea']),
 ('topology', 'Boundaries and counterexamples sharpen the picture', 'Exercise insights connected boundary crossing, total disconnectedness, and the behavior of different topologies on sequence spaces.', ['9b830f2']),
 ('number', 'Divisibility becomes a new thread', 'Basic divisibility properties were recorded with proofs and the integer-multiplier mechanism that makes them work.', ['3f9d48b']),
 ('number', 'Division with a controlled remainder', 'The division algorithm and its proof were added to the number-theory reference.', ['fad4280']),
 ('number', 'Bézout through integer linear combinations', 'The gcd and Bézout identity gained examples and a proof organized around the structure of integer linear combinations.', ['a8f6ef6','54b45dd']),
 ('putnam', 'Number theory meets geometric coloring', 'Problems 3 and 4 added prime-square reasoning and a three-color distance argument, including the role of quantifiers.', ['67a3b9e','a4ef1c7']),
 ('topology', 'From coordinate tests to arbitrary products', 'The continuity criterion for maps into products and the finite-coordinate connectedness argument were developed, with the generalization made explicit.', ['3f26de9','7fa9cf1','ebce4a5']),
 ('topology', 'A useful limit to a closure identity', 'The finite-union closure identity was paired with an infinite-union counterexample, preserving why the hypothesis matters.', ['1f986a0']),
 ('topology', 'The supremum argument opens the way to IVT', 'Linear continua and the supremum proof led to connected real intervals and a generalized Intermediate Value Theorem.', ['255d143','06a6b52']),
 ('putnam', 'Area overlap becomes a proof tool', 'Problem 5 added an area-overlap argument and observations that can be reused beyond the particular problem.', ['555ce91']),
 ('topology', 'Paths expose a subtle logical bridge', 'The path-connectedness argument distinguishes a connected path image from connectedness of the whole space. The ordered-square example develops the obstruction in the converse direction.', ['4116510','2247b0d','94ea36a']),
 ('ai', 'Uncertainty, probability, and normalization', 'Notes distinguished uncertainty types, developed the probability sum rule, and unpacked the normalizing constant in Bayes’ rule. These notes were later brought into the shared AI reference.', ['9561f59','03993b3','6ed6a1d']),
 ('putnam', 'A concise contradiction for a coloring problem', 'Problem 6 gained a written contradiction argument for three-coloring the integers.', ['da8b95c']),
 ('topology', 'Cut points distinguish spaces', 'Mutual embeddings, homeomorphism obstructions, and cut-point reasoning were connected across examples and exercises.', ['0f47174','ac4ae1d','a523ae2']),
 ('topology', 'Symmetry turns into an IVT argument', 'An antipodal-symmetry observation was preserved alongside its connection to the Intermediate Value Theorem.', ['06b7b5a']),
 ('ai', 'Least squares acquires a geometric picture', 'The sample-mean intercept derivation became a family of lines rotating about the mean point, with a schematic connecting data space and parameter space.', ['bfd6df8','af9129a']),
 ('ai', 'Normal equations become orthogonal projection', 'Simultaneous first-order conditions were interpreted as residual balancing and orthogonal projection, with an explanation of why a least-squares fit exists.', ['d318b63','c38d676','7c881c6']),
 ('putnam', 'Two routes through a multiplicative-function problem', 'Problem 7 gained elementary power-comparison and logarithmic arguments. A remaining prompt explicitly asks for independent rediscovery of the comparisons.', ['23448c1']),
 ('topology', 'Connected order reveals both cuts and jumps', 'The converse for connected ordered spaces was completed with order density and the least-upper-bound argument, tying the two obstructions together.', ['f66b7e7','245aede']),
 ('ai', 'Feature maps decide what a model can see', 'Patient, text, and image examples distinguish raw inputs from feature vectors. Sparse versus dense describes nonzero coordinates, while a representation can discard information before learning begins.', ['5101c7b', '4471199', 'c2f6e67', 'e4ce3ae']),
 ('ai', 'Training chooses a function from a hypothesis class', 'The notes separate the learning algorithm from its prediction function and compare affine, quadratic, and tree hypotheses. The same input and output spaces can support different restrictions on what can be learned.', ['958134e', '9a7c133', '01722c8']),
 ('ai', 'Perfect training fit does not ensure generalization', 'Loss, empirical risk, and ERM are connected to population risk. A memorization counterexample shows why zero training error is insufficient, and argmin is unpacked as a set of minimizing functions.', ['a6fc1db', '2d75ef2', '6084e8d', 'f1c8524']),
 ('topology', 'Pasting turns local paths into a route through a union', 'A closed-set proof of the pasting lemma supports path concatenation. Joining through a common point then gives path-connected unions and explains transitivity of path components.', ['524602f', 'a24d489', '4e96d46', '355c666']),
 ('topology', 'Coordinate paths and composition preserve path connectedness', 'Products use coordinatewise paths in the product topology; continuous images use composition. Choosing two preimages is distinguished from choosing representatives for every fiber at once.', ['02553b1', '227fefd']),
 ('topology', 'Closure gives approximation without a path', 'The topologist’s sine curve gains a path obstruction: oscillation near the added vertical segment contradicts continuity of a proposed path. Closure preserves connectedness while path connectedness can fail.', ['af0246f']),
 ('topology', 'Interior and boundary do not determine connectedness', 'Joined disks and an interval show that connectedness need not pass to interior or boundary. Rational-set counterexamples show the converse fails too: boundary points can connect the boundary while remaining absent from the set.', ['48d88d1', '7290045']),
 ('ai', 'Validation selects; an untouched test set evaluates', 'A worked spam-filter example separates fitting, model selection, and testing. The risk calculation explains unbiased test loss, distinguishes random losses from realizations, and identifies independence and distribution assumptions.', ['54e5b37', 'a3d36c7', 'ce8e999', 'c63fef3', '22da7e4', '354988b', 'cd5be12']),
 ('ai', 'Nearest neighbors turn local similarity into a vote', 'The first k-NN notes connect the geometric intuition to a formal neighbor set and majority vote. Distance ties, voting ties, and repeated labels are made explicit; the example is illustrative rather than an experiment.', ['1a594d3']),
 ('topology', 'Compactness turns arbitrary covers into finite choices', 'The opening examples distinguish infinite from noncompact and bounded from compact. The ambient-cover criterion lifts subspace-open covers and restricts the selected finite cover back to the original family.', ['11bcf95', '6198928', '9850000', 'ae62a00', '067fd47']),
 ('topology', 'Compact sets interact with separation and continuous maps', 'Closed-subspace compactness is joined by Hausdorff closedness, point-versus-compact-set separation, preservation by continuous images, and the compact-to-Hausdorff bijection criterion. Coarser topologies preserve compactness.', ['90b1f83', '680aeb2', '0759524', 'c80a215']),
 ('topology', 'A tube bridges slices and finite products', 'The tube lemma packages a compact vertical slice inside one neighborhood. Compactness is applied first to the slice and then to the other factor, producing a finite subcover of the original cover.', ['83c44e6', 'd1e248a']),
 ('topology', 'Complements connect open covers with finite intersections', 'The closed-set compactness criterion is proved in both directions using De Morgan’s laws. Its quantifiers distinguish finite selections from the entire collection; nested nonempty closed sets follow as a corollary.', ['0f0d085', 'd997735', '887f293', '85952f5']),
 ('analysis', 'The chain rule survives a vanishing inner increment', 'The first analysis notes prove continuity from differentiability and develop two chain-rule proofs. Extending the difference quotient and using little-o both address the case where the inner increment is zero.', ['99f2e76', 'a1ba055', 'a944591']),
 ('analysis', 'Straight-line derivatives miss a curved obstruction', 'Directional derivatives are typed as output velocities. The parabola example has every directional derivative but fails continuity and composition; the exercise map sends a straight line into the same parabola.', ['925a8d9', '41696bb', 'b052046', '5ea36ee', 'e45a057']),
 ('analysis', 'A derivative controls all small increments at once', 'Vector convergence and function limits lead to the normalized-error definition of a multivariable derivative. Basis vectors prove uniqueness; directional derivatives become a linear function of direction, and removing the normalization proves continuity.', ['4533924', '33c99e7', 'a197aa7', 'c41914d', '2f2dbcd', '9e9daf7']),
 ('analysis', 'The Jacobian separates input directions from output components', 'The new overview distinguishes a scalar partial derivative, a component function’s full derivative, and the Jacobian. Rows index outputs and columns index inputs; the implications to be established are stated separately from completed proofs.', ['024b006', '31be595', '227ef06']),
 ('ai', 'Matrix shapes make least squares concrete', 'A worked rectangular design matrix connects feature augmentation, predictions, residuals, RSS, and prediction on new inputs. The normal equations are derived from scalar conditions; a residual plot makes the errors visible.', ['4fa201f', '3dbfa0e', 'e10680a', '4db2a98']),
 ('ai', 'A regression score can become a classification rule', 'The notes distinguish a fitted real-valued score from its thresholded label, explain the input-output hyperplane, and separate sources of classification error.', ['39c4696', '9e2c95b', '776a873']),
 ('ai', 'Choosing a distance defines which neighbors count', 'Minkowski distance choices, including the infinity norm, make the neighborhood geometry explicit. The discussion ties distance to the representation and to meaningful similarity for prediction.', ['dcff2d6']),
 ('ai', 'Closer inputs still leave random labels', 'The Bayes rule chooses the most probable label; the asymptotic binary 1-NN calculation gives error 2p(1-p) and its factor-two bound. More data bring inputs close without eliminating label randomness.', ['0cc3a38', 'b2cebca', 'c42da9f']),
 ('ai', 'Locality has an exponential sample-size cost', 'The volume argument derives expected local counts with indicators, distinguishes coordinate width from probability mass, and visualizes 0.9 to the d. Intrinsic-dimensional structure explains when the uniform ambient-space model can overstate the difficulty.', ['eb1fcae', '0ebef7a', '7a911b6', 'ab2854a', '1b9731f', '092847e']),
 ('ai', 'Conditioning changes what another event tells us', 'Conditional independence is developed from the conditional-probability definitions, including the positivity assumptions needed to divide. The common-cause example separates an intuitive explanation from an automatic guarantee.', ['02e2f33']),
 ('ai', 'Uncertainty distinguishes the model from the outcome', 'The fair-coin example sharpens epistemic versus aleatoric uncertainty: knowing the data-generating probability does not remove randomness in the next outcome.', ['0424d25', '931a6e0']),
]


# Exact source locations and optional recall questions, keyed by first evidence ref.
# A PDF link opens the relevant destination; the source link remains usable
# without a TeX installation. No recall attempts or review scores are recorded.
REVISIT = {
 'ee5a0f0': ('putnam/chapters/01-methods-of-proof.tex', r'\label{prob:irrational-sum-of-square-roots}', 'How does rearranging before squaring reduce the sum to a single irrationality obstruction?'),
 'f04b66b': ('topology/chapters/10-connectedness.tex', r'\subsection{Constructing Connected Spaces}', 'Why does a common point prevent a family of connected subspaces from splitting across a separation?'),
 '343dcea': ('putnam/chapters/01-methods-of-proof.tex', r'\label{prob:nine-consecutive-integers}', 'Which divisibility or size obstruction rules out equal products of the two groups?'),
 '9b830f2': ('topology/chapters/10-connectedness.tex', r'\begin{prop}[Connected sets crossing a set meet its boundary]', 'If a connected set avoids the boundary, how would meeting both sides create a separation?'),
 '3f9d48b': ('number-theory/chapters/01-divisibility.tex', r'\begin{thm}[Theorem 1.1:', 'How does writing each divisible integer as a multiple explain preservation under integer linear combinations?'),
 'fad4280': ('number-theory/chapters/01-divisibility.tex', r'\begin{thm}[Theorem 1.2:', 'Why does the least nonnegative value of b − qa have to be smaller than a?'),
 'a8f6ef6': ('number-theory/chapters/01-divisibility.tex', r'\begin{defi}[Greatest common divisor', 'Why should the least positive integer linear combination divide both original integers?'),
 '67a3b9e': ('putnam/chapters/01-methods-of-proof.tex', r'\label{prob:pairwise-relatively-prime-composites}', 'What arithmetic obstruction makes the prime-square argument work, and where does coprimality enter?'),
 '3f26de9': ('topology/chapters/04-product-topology.tex', r'\paragraph*{Theorem 19.6', 'Why do tests on individual coordinates suffice for continuity into the product topology, but fail for the box topology?'),
 '1f986a0': ('topology/chapters/06-closed-sets-and-limit-points.tex', r'\paragraph*{Closure and finite unions.}', 'Exactly where does the proof use finiteness, and what point is missing in the infinite-union counterexample?'),
 '255d143': ('topology/chapters/10-connectedness.tex', r'\subsection{Connectedness in Ordered Spaces}', 'What contradiction arises on each side of the proposed supremum, and where is order density needed?'),
 '555ce91': ('putnam/chapters/01-methods-of-proof.tex', r'\label{prob:nine-planar-surfaces}', 'How can an area comparison force an overlap without locating the overlap explicitly?'),
 '4116510': ('topology/chapters/10-connectedness.tex', r'\subsection{Path Connectedness}', 'Why is one connected path image insufficient, while the existence of a path between every pair of points settles connectedness?'),
 '9561f59': ('ai/chapters/02-probability-and-inference.tex', r'\subsection{Product Rule', 'Why is the denominator in Bayes’ rule a sum over the alternative hypotheses?'),
 'da8b95c': ('putnam/chapters/01-methods-of-proof.tex', r'\label{prob:integer-coloring-distances-235}', 'Which forced colors create the contradiction, and what assumption makes the forcing possible?'),
 '0f47174': ('topology/chapters/10-connectedness.tex', r'\subsection{Distinguishing Spaces by Connectedness}', 'Why does removing a point reveal a homeomorphism obstruction that mutual embeddings can miss?'),
 '06b7b5a': ('topology/chapters/10-connectedness.tex', r'\paragraph*{Proof idea: turn equality into a sign change.}', 'How does antipodal symmetry produce opposite signs so that the Intermediate Value Theorem applies?'),
 'bfd6df8': ('ai/chapters/04-linear-regression.tex', r'\label{subsec:least-squares-intercept}', 'Why does the optimal intercept for any fixed slope force the line to pass through the sample-mean point?'),
 'd318b63': ('ai/chapters/04-linear-regression.tex', r'\label{subsec:normal-equations-geometry}', 'Can I explain why the residual is perpendicular to the column space, and why the fitted vector is unique even when the coefficients are not?'),
 '23448c1': ('putnam/chapters/01-methods-of-proof.tex', r'\label{prob:increasing-multiplicative-f2-3}', 'Can I independently discover the two power comparisons that pin down the multiplicative function?'),
 'f66b7e7': ('topology/chapters/10-connectedness.tex', r'\paragraph*{Missing cuts versus jumps.}', 'How would a missing supremum or an order jump separate the space?'),
 '5101c7b': ('ai/chapters/01-supervised-learning.tex', '\\paragraph*{Feature representation.}', 'What information does a bag-of-words map discard, and can a model recover it from the feature vector?'),
 '958134e': ('ai/chapters/01-supervised-learning.tex', '\\subsection{Training, Prediction, and Generalization}', 'How do a hypothesis class, a learning algorithm, and a fitted hypothesis differ?'),
 'a6fc1db': ('ai/chapters/03-decision-theory.tex', r'\label{subsec:erm-generalization}', 'Why can a memorizing function minimize empirical risk without predicting well on fresh inputs?'),
 '524602f': ('topology/chapters/10-connectedness.tex', '\\begin{prop}[Concatenation of paths]', 'Where does the pasting lemma enter, and why does a common-point union need only two paths at a time?'),
 '02553b1': ('topology/chapters/10-connectedness.tex', '\\begin{thm}[Products of path-connected spaces]', 'Why do coordinatewise paths give a continuous product path, and why does the topology matter?'),
 'af0246f': ('topology/chapters/10-connectedness.tex', '\\begin{eg}[Closure need not preserve path connectedness]', 'How would a path leaving the vertical segment force both sine values arbitrarily close to one time?'),
 '48d88d1': ('topology/chapters/10-connectedness.tex', '\\begin{eg}[Interior and boundary need not preserve connectedness]', 'How can points missing from a set connect its boundary without connecting the set itself?'),
 '54e5b37': ('ai/chapters/01-supervised-learning.tex', '\\subsection{Training, Validation, and Test Splits}', 'Why does selecting a model using validation results make an untouched test set necessary?'),
 '1a594d3': ('ai/chapters/06-nearest-neighbors.tex', '\\paragraph*{Formal classification rule.}', 'How do distance ties differ from voting ties, and why must repeated labels count separately?'),
 '11bcf95': ('topology/chapters/11-compactness.tex', '\\subsection{Open Covers and Compactness}', 'Why must a compactness proof extract sets from the given arbitrary cover?'),
 '90b1f83': ('topology/chapters/11-compactness.tex', '\\begin{thm}[Compact subsets of Hausdorff spaces', 'Where does compactness turn the many Hausdorff neighborhoods into finitely many?'),
 '83c44e6': ('topology/chapters/11-compactness.tex', '\\begin{lemma}[The tube lemma', 'Why is covering a vertical slice insufficient until we obtain a tube?'),
 '0f0d085': ('topology/chapters/11-compactness.tex', '\\subsection{The Finite Intersection Property}', 'How does failure of a finite subcover become the finite intersection property of the complements?'),
 '99f2e76': ('analysis/chapters/01-differentiation.tex', '\\begin{thm}[Chain rule]', 'Why can the inner increment vanish for nonzero t, and how do both proofs handle it?'),
 '925a8d9': ('analysis/chapters/01-differentiation.tex', '\\subsection{Directional Derivatives: A First Attempt}', 'Why does knowing the limit on every fixed line fail to control approach along a parabola?'),
 '4533924': ('analysis/chapters/01-differentiation.tex', '\\subsection{Differentiability as Linear Approximation}', 'Why multiply the normalized error by the increment norm before proving continuity?'),
 '024b006': ('analysis/chapters/01-differentiation.tex', '\\subsection{Partial Derivatives and the Jacobian}', 'What are the types of a partial derivative, a component derivative, and the full Jacobian?'),
 '4fa201f': ('ai/chapters/04-linear-regression.tex', '\\subsection{Multiple Linear Regression', 'How does each matrix dimension follow from the number of observations and features?'),
 '39c4696': ('ai/chapters/05-linear-classification.tex', '\\subsection{Linear Regression Used for Classification}', 'What changes when we threshold a real-valued regression prediction to obtain a class?'),
 'dcff2d6': ('ai/chapters/06-nearest-neighbors.tex', '\\subsection{Choosing a Distance Metric}', 'How do Euclidean and infinity-norm neighborhoods differ geometrically?'),
 '0cc3a38': ('ai/chapters/06-nearest-neighbors.tex', '\\subsection{The Asymptotic Error of 1-NN}', 'Why can 1-NN have higher limiting error than the Bayes rule even when the input distance tends to zero?'),
 'eb1fcae': ('ai/chapters/06-nearest-neighbors.tex', '\\subsection{The Curse of Dimensionality}', 'With fixed sample size, why can collecting more neighbors sacrifice the locality needed for similar labels?'),
 '02e2f33': ('ai/chapters/02-probability-and-inference.tex', '\\subsection{Conditional Independence of Events}', 'Under which positivity assumptions is conditional independence equivalent to P(A given B and C) = P(A given C)?'),
 '0424d25': ('ai/chapters/03-decision-theory.tex', '\\subsection{Uncertainty in Prediction}', 'How can a coin’s probability be known while its next outcome remains uncertain?'),
}

def note_link(path, marker, head, milestone_id):
    source_path = ROOT / path
    source = source_path.read_text()
    if marker not in source:
        raise ValueError(f'Review the milestone link: {marker!r} is missing from {path}')
    position = source.index(marker)
    line = source[:position].count('\n') + 1
    subject = path.split('/')[0]
    # Explicit destinations stay stable when sections are inserted or reordered.
    destination = 'roadmap-' + milestone_id
    anchor = r'\hypertarget{' + destination + '}{}'
    # New milestones can link directly to source without changing the notes.
    pdf = f'{subject}/build/main.pdf#nameddest={destination}' if anchor in source else None
    source_url = f"{REPOSITORY}/blob/{head['sha']}/{path}#L{line}"
    pdf_path = ROOT / subject / 'build/main.pdf'
    # An older PDF does not contain newly added destinations; use the source
    # until the notes have been rebuilt and this snapshot refreshed.
    pdf_current = pdf is not None and pdf_path.exists() and pdf_path.stat().st_mtime >= source_path.stat().st_mtime
    return {'href': pdf if pdf_current else source_url,
            'pdf': pdf, 'source': source_url, 'path': path, 'line': line}

def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args], text=True).strip()

def commit(ref):
    raw = git('show', '-s', '--format=%H%x1f%aI%x1f%s', ref).split('\x1f')
    stamp = dt.datetime.fromisoformat(raw[1].replace('Z', '+00:00')).astimezone(ZONE)
    return {'sha': raw[0], 'date': stamp.date().isoformat(), 'timestamp': stamp.isoformat(), 'title': raw[2],
            'url': f'{REPOSITORY}/commit/{raw[0]}'}

def snapshot():
    head = commit('HEAD')
    milestones = []
    for track, title, description, refs in MILESTONES:
        evidence = [commit(ref) for ref in refs]
        for entry in evidence:
            subprocess.run(['git','-C',str(ROOT),'merge-base','--is-ancestor',entry['sha'],'HEAD'], check=True)
        # Group a multi-commit insight on the latest date supported by its evidence.
        path, marker, recall = REVISIT[refs[0]]
        milestones.append({'id':refs[0], 'track':track,'title':title,'description':description,
                           'date':max(c['date'] for c in evidence),'firstRecorded':min(c['date'] for c in evidence),'evidence':evidence,
                           'note':note_link(path, marker, head, refs[0]), 'recall':recall})
    milestones.sort(key=lambda m:max(c['timestamp'] for c in m['evidence']))
    paths = ['topology/chapters','number-theory/chapters','ai/chapters',
             'deep-learning/chapters','putnam/chapters','analysis/chapters']
    history = []
    grouped = {}
    refs = git('log','--no-merges','--format=%H','--',*paths).splitlines()
    for ref in refs:
        item = commit(ref)
        if item['title'] not in grouped:
            group = {'title':item['title'], 'date':item['date'], 'commits':[]}
            grouped[item['title']] = group
            history.append(group)
        grouped[item['title']]['commits'].append(item)
    return {'version':2,'timezone':str(ZONE),'head':head,'repository':REPOSITORY,
            'reviewedThrough':REVIEWED_THROUGH,
            'refreshedAt':dt.datetime.now(ZONE).isoformat(timespec='seconds'),
            'milestones':milestones,'history':history}

if __name__ == '__main__':
    data = snapshot()
    html = PAGE.read_text()
    pattern = r'(<script id="progress-data" type="application/json">)[\s\S]*?(</script>)'
    encoded = json.dumps(data,ensure_ascii=False,indent=2).replace('<','\\u003c')
    if not re.search(pattern, html):
        raise SystemExit('Progress data placeholder not found; no files changed.')
    updated = re.sub(pattern,lambda match:match[1]+'\n'+encoded+'\n'+match[2],html,count=1)
    PAGE.write_text(updated)
    print(f"Embedded {len(data['milestones'])} reviewed milestones and {sum(len(g['commits']) for g in data['history'])} note-history commits through {data['head']['sha'][:7]}.")
