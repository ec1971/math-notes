#!/usr/bin/env python3
"""Refresh the daily journal, Git activity, and checked summaries offline.

--draft --since YYYY-MM-DD --until YYYY-MM-DD prints period evidence for review.
Daily topic summaries live in journal.json; longer reviews in milestones.json.
Git activity never implies mastery.
Author: Jingchao Liu
"""
import argparse
from collections import Counter, defaultdict
import datetime as dt
import json
from pathlib import Path
import re
import subprocess
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'study-tracker/index.html'
CATALOG = ROOT / 'study-tracker/milestones.json'
JOURNAL = ROOT / 'study-tracker/journal.json'
ZONE = ZoneInfo('America/New_York')
REPO = 'https://github.com/ec1971/math-notes'
SUBJECTS = {
    'topology': 'Topology', 'analysis': 'Analysis',
    'linear-algebra': 'Linear algebra', 'measure-theory': 'Measure theory · Tao',
    'impa-measure-theory': 'Measure theory · IMPA',
    'fourier-analysis': 'Fourier analysis', 'probability': 'Probability',
    'markov-chains': 'Markov chains',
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
        result.append(dict(sha=sha, date=stamp.date().isoformat(), timestamp=stamp.isoformat(), title=title,
                           files=files, subjects=sorted({p.split('/')[0] for p in files}),
                           url=f'{REPO}/commit/{sha}'))
    return sorted(result, key=lambda c: (c['timestamp'], c['sha']), reverse=True)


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


def journal(commits):
    """Append recorded days and commits, preserving the learner's own notes."""
    catalog = json.loads(JOURNAL.read_text()) if JOURNAL.exists() else {
        'author': 'Jingchao Liu', 'timezone': str(ZONE), 'days': []}
    days = {}
    for entry in catalog['days']:
        day = entry['date']
        date(day)
        if day in days:
            raise ValueError(f'Duplicate journal date: {day}')
        if not all(isinstance(entry.get(key, ''), str) for key in ('reflection', 'next')):
            raise ValueError(f'Journal notes must be text: {day}')
        if not isinstance(entry.get('commits', []), list):
            raise ValueError(f'Journal commits must be a list: {day}')
        summaries = entry.get('summaries', {})
        if not isinstance(summaries, dict) or any(
                subject not in SUBJECTS or not isinstance(text, str) or not text.strip()
                for subject, text in summaries.items()):
            raise ValueError(f'Invalid daily topic summaries: {day}')
        days[day] = {**entry, 'commits': list(entry.get('commits', []))}
    for commit in reversed(commits):
        entry = days.setdefault(commit['date'], dict(
            date=commit['date'], reflection='', next='', commits=[]))
        if commit['sha'] not in entry['commits']:
            entry['commits'].append(commit['sha'])
    catalog['days'] = [days[day] for day in sorted(days)]
    return catalog


def topic_labels(commits):
    """Use changed chapter names as a factual fallback, rather than edit messages."""
    paths = defaultdict(Counter)
    for commit in commits:
        for value in commit['files']:
            path = Path(value)
            subject = path.parts[0]
            paths[commit['date'], subject][value] += 1
    result = {}
    for key, counts in paths.items():
        chapters = {path: count for path, count in counts.items() if '/chapters/' in path}
        candidates = Counter(chapters or counts)
        labels = []
        for value, _ in candidates.most_common():
            stem = re.sub(r'^(?:appendix[-_])?\d+[-_]', '', Path(value).stem)
            text = re.sub(r'[-_]+', ' ', stem).strip()
            if not text or text.lower() in ('main', 'readme'):
                continue
            text = text[0].upper() + text[1:]
            if text not in labels:
                labels.append(text)
            if len(labels) == 2:
                break
        result[key] = ' · '.join(labels) or 'Notes and exercises'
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
    checked = milestones(head)
    daily = journal(commits)
    labels = topic_labels(commits)
    display_days = [{**entry, 'topics': {
        subject: text for (day, subject), text in labels.items() if day == entry['date']
    }} for entry in daily['days']]
    data = dict(author='Jingchao Liu', timezone=str(ZONE), head=head,
                subjects=SUBJECTS, milestones=checked, activity=commits,
                journal=display_days)
    encoded = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    html = PAGE.read_text()
    pattern = r'(<script id="progress-data" type="application/json">)[\s\S]*?(</script>)'
    updated, count = re.subn(pattern, lambda m: m[1] + '\n' + encoded + '\n' + m[2], html)
    if count != 1:
        raise ValueError('Expected exactly one progress-data placeholder; no files changed')
    JOURNAL.write_text(json.dumps(daily, ensure_ascii=False, indent=2) + '\n')
    PAGE.write_text(updated)
    print(f'Updated {PAGE.relative_to(ROOT)}: {len(daily["days"])} journal days, {len(commits)} math commits, snapshot {head[:7]}.')


if __name__ == '__main__':
    main()
