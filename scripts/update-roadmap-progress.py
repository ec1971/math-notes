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
]

def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args], text=True).strip()

def commit(ref):
    raw = git('show', '-s', '--format=%H%x1f%aI%x1f%s', ref).split('\x1f')
    stamp = dt.datetime.fromisoformat(raw[1]).astimezone(ZONE)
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
        milestones.append({'track':track,'title':title,'description':description,
                           'date':max(c['date'] for c in evidence),'evidence':evidence})
    milestones.sort(key=lambda m:max(c['timestamp'] for c in m['evidence']))
    paths = ['topology/chapters','number-theory/chapters','ai/chapters',
             'deep-learning/chapters','putnam/chapters']
    history = []
    seen = set()
    refs = git('log','--no-merges','--format=%H','--',*paths).splitlines()
    for ref in refs:
        item = commit(ref)
        if item['title'] in seen:
            continue
        seen.add(item['title'])
        history.append(item)
    return {'version':1,'timezone':str(ZONE),'head':head,'repository':REPOSITORY,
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
    print(f"Embedded {len(data['milestones'])} reviewed milestones and {len(data['history'])} note-history entries through {data['head']['sha'][:7]}.")
