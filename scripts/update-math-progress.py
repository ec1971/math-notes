#!/usr/bin/env python3
"""Embed math activity and checked summaries in the offline progress page.

--draft --since YYYY-MM-DD --until YYYY-MM-DD prints period evidence for review.
Only milestones.json supplies summaries; Git activity never implies mastery.
Author: Jingchao Liu
"""
import argparse
import datetime as dt
import json
from pathlib import Path
import re
import subprocess
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'study-tracker/index.html'
CATALOG = ROOT / 'study-tracker/milestones.json'
ZONE = ZoneInfo('America/New_York')
REPO = 'https://github.com/ec1971/math-notes'
SUBJECTS = {
    'topology': 'Topology', 'analysis': 'Analysis',
    'linear-algebra': 'Linear algebra', 'measure-theory': 'Measure theory · Tao',
    'impa-measure-theory': 'Measure theory · IMPA',
    'fourier-analysis': 'Fourier analysis', 'probability': 'Probability',
    'number-theory': 'Number theory', 'putnam': 'Putnam',
}


def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args], text=True).strip()


def date(value):
    return dt.date.fromisoformat(value)


def source_path(value):
    path = Path(value)
    if path.is_absolute() or '..' in path.parts or path.parts[0] not in SUBJECTS:
        raise ValueError(f'Invalid math source path: {value}')
    return path


def activity():
    paths = [f'{s}/{area}' for s in SUBJECTS
             for area in ('chapters', 'appendices', 'notebooks', 'exercises')]
    # One Git process for the whole history; dates use the study timezone.
    raw = git('log', '--no-merges', '--format=%x1e%H%x1f%aI%x1f%s',
              '--name-only', '--', *paths)
    result = []
    for block in raw.split('\x1e'):
        if not block.strip():
            continue
        header, *files = block.strip().splitlines()
        sha, timestamp, title = header.split('\x1f', 2)
        files = [p for p in files if p and Path(p).suffix in ('.tex', '.ipynb', '.md')]
        if not files:
            continue
        stamp = dt.datetime.fromisoformat(timestamp.replace('Z', '+00:00')).astimezone(ZONE)
        result.append(dict(sha=sha, date=stamp.date().isoformat(), title=title,
                           files=files, subjects=sorted({p.split('/')[0] for p in files}),
                           url=f'{REPO}/commit/{sha}'))
    return sorted(result, key=lambda c: (c['date'], c['sha']), reverse=True)


def milestones(head):
    data = json.loads(CATALOG.read_text())
    result, seen = [], set()
    for entry in data['milestones']:
        if entry['id'] in seen or entry['subject'] not in SUBJECTS:
            raise ValueError(f"Duplicate ID or unknown subject: {entry['id']}")
        seen.add(entry['id'])
        if date(entry['start']) > date(entry['end']):
            raise ValueError(f"Reversed period: {entry['id']}")
        if not entry['summary'].strip() or not entry['title'].strip() or not entry['evidence']:
            raise ValueError(f"Summary, title, and evidence required: {entry['id']}")
        evidence = []
        for ref in entry['evidence']:
            sha = git('rev-parse', '--verify', ref + '^{commit}')
            subprocess.run(['git', '-C', str(ROOT), 'merge-base', '--is-ancestor', sha, head], check=True)
            evidence.append(dict(sha=sha, url=f'{REPO}/commit/{sha}'))
        sources = []
        for value in entry['sources']:
            path = source_path(value)
            # Historic paths can have been renamed; pin these to their evidence.
            revision = head if (ROOT / path).exists() else evidence[-1]['sha']
            git('cat-file', '-e', f'{revision}:{value}')
            sources.append(dict(path=value, url=f'{REPO}/blob/{revision}/{value}'))
        result.append({**entry, 'evidence': evidence, 'sources': sources})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--draft', action='store_true', help='Print evidence for a period; do not modify files')
    parser.add_argument('--since', type=date, help='Inclusive starting date (New York)')
    parser.add_argument('--until', type=date, help='Inclusive ending date (New York)')
    args = parser.parse_args()
    if (args.since or args.until) and not args.draft:
        parser.error('--since and --until belong with --draft')
    commits = activity()
    if args.draft:
        end = args.until or dt.datetime.now(ZONE).date()
        start = args.since or end - dt.timedelta(days=13)
        if start > end:
            parser.error('--since must not be after --until')
        selected = [c for c in commits if start <= date(c['date']) <= end]
        drafts = []
        for subject in SUBJECTS:
            matches = [c for c in selected if subject in c['subjects']]
            if matches:
                drafts.append(dict(subject=subject, start=str(start), end=str(end),
                                   title='', summary='',
                                   evidence=[c['sha'] for c in matches],
                                   sources=sorted({p for c in matches for p in c['files'] if p.startswith(subject+'/')}),
                                   commits=matches))
        print(json.dumps({'notice': 'Evidence for review, not completed-study claims. Check diffs and current notes before adding a concise milestone.',
                          'periods': drafts}, ensure_ascii=False, indent=2))
        return
    head = git('rev-parse', 'HEAD')
    data = dict(author='Jingchao Liu', timezone=str(ZONE), head=head,
                subjects=SUBJECTS, milestones=milestones(head), activity=commits)
    encoded = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    html = PAGE.read_text()
    pattern = r'(<script id="progress-data" type="application/json">)[\s\S]*?(</script>)'
    updated, count = re.subn(pattern, lambda m: m[1] + '\n' + encoded + '\n' + m[2], html)
    if count != 1:
        raise ValueError('Expected exactly one progress-data placeholder; no files changed')
    PAGE.write_text(updated)
    print(f'Updated {PAGE.relative_to(ROOT)}: {len(data["milestones"])} summaries, {len(commits)} math commits, snapshot {head[:7]}.')


if __name__ == '__main__':
    main()
