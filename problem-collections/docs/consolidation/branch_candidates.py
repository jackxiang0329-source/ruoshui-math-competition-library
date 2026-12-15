#!/usr/bin/env python3
"""Read-only ancestry audit of a complete local Git mirror; never deletes refs."""
import argparse
import json
import subprocess
from pathlib import Path


def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args], text=True).strip()


def audit(repo, default):
    if git(repo, 'rev-parse', '--is-bare-repository') != 'true':
        raise ValueError('Use a fresh authorized bare mirror')
    if git(repo, 'rev-parse', '--is-shallow-repository') != 'false':
        raise ValueError('Shallow history cannot establish ancestry reliably')
    base = 'refs/heads/' + default
    git(repo, 'check-ref-format', base)
    raw = git(repo, 'for-each-ref', '--format=%(refname)%09%(objectname)', 'refs/heads/')
    refs = dict(line.split('\t') for line in raw.splitlines())
    if base not in refs:
        raise ValueError('Default branch missing from mirror')
    head = refs[base]
    rows = []
    for ref, sha in sorted(refs.items()):
        if ref == base:
            continue
        behind, ahead = map(int, git(repo, 'rev-list', '--left-right', '--count', head + '...' + sha).split())
        rows.append({'branch': ref.removeprefix('refs/heads/'), 'head': sha,
                     'ahead': ahead, 'behind': behind,
                     'status': 'ancestry-candidate' if ahead == 0 else 'retain-review'})
    if git(repo, 'for-each-ref', '--format=%(refname)%09%(objectname)', 'refs/heads/') != raw:
        raise RuntimeError('Branch refs changed during audit; rerun')
    return {'default': default, 'default_head': head, 'branches': rows,
            'limitations': 'Ancestry only. Verify remote heads, active PRs, rules, deployments, references and backups before deletion.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('mirror', type=Path)
    p.add_argument('--default', default='main')
    args = p.parse_args()
    print(json.dumps(audit(args.mirror.resolve(), args.default), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
