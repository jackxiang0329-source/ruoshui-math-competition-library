#!/usr/bin/env python3
"""Stage a complete Git subtree with both histories, without pushing or archiving."""
import argparse
from pathlib import Path, PurePosixPath
import subprocess


def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args])


def tree(repo, rev):
    out = {}
    for entry in git(repo, 'ls-tree', '-rz', '--full-tree', rev).split(b'\0'):
        if entry:
            metadata, path = entry.split(b'\t', 1)
            out[path] = metadata
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('target', type=Path)
    p.add_argument('source', type=Path, help='Local authorized clone of source repo')
    p.add_argument('--source-ref', default='refs/heads/main')
    p.add_argument('--target-ref', default='refs/heads/main')
    p.add_argument('--prefix', required=True)
    p.add_argument('--branch', required=True)
    a = p.parse_args()
    target, source = a.target.resolve(), a.source.resolve()
    prefix = PurePosixPath(a.prefix)
    if target == source or prefix.is_absolute() or not prefix.parts or '..' in prefix.parts or '.git' in prefix.parts:
        p.error('Invalid source, target, or prefix')
    if git(target, 'status', '--porcelain', '--untracked-files=all').strip():
        p.error('Target worktree must be clean')
    base = git(target, 'rev-parse', '--verify', a.target_ref + '^{commit}').decode().strip()
    src = git(source, 'rev-parse', '--verify', a.source_ref + '^{commit}').decode().strip()
    before = tree(target, base)
    incoming = tree(source, src)
    if not incoming:
        p.error('Empty source tree')
    dest = prefix.as_posix().encode('utf-8')
    if any(k == dest or k.startswith(dest + b'/') or dest.startswith(k + b'/') for k in before):
        p.error('Prefix collides with existing destination content')
    if any(v.startswith(b'160000 ') for v in incoming.values()):
        p.error('Source contains submodules; review their separate history and access first')
    git(target, 'check-ref-format', '--branch', a.branch)
    git(target, 'fetch', '--no-tags', str(source), src)
    git(target, 'switch', '-c', a.branch, base)
    git(target, 'subtree', 'add', '--prefix=' + prefix.as_posix(), src)
    head = git(target, 'rev-parse', 'HEAD').decode().strip()
    expected = dict(before)
    expected.update({dest + b'/' + k: v for k, v in incoming.items()})
    if tree(target, head) != expected:
        raise RuntimeError('Tree differs from exact expected map; do not push')
    for parent in (base, src):
        git(target, 'merge-base', '--is-ancestor', parent, head)
    print(f'PASS: {len(incoming)} source entries; {len(before)} original entries unchanged')
    print(f'Source {src}\nTarget {base}\nCandidate {head}\nBranch {a.branch}')
    print('Local candidate only. Review ACL, history, LFS, links, templates, and real builds before pushing.')


if __name__ == '__main__':
    main()
