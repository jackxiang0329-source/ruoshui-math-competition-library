#!/usr/bin/env python3
"""Create and independently restore-check a private, local all-ref Git bundle."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile


def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args], stderr=None)


def refs(repo):
    raw = git(repo, 'for-each-ref', '--format=%(refname)%09%(objectname)%09%(symref)')
    return dict((r, {'sha': s, 'symref': t}) for r, s, t in
                (line.split('\t') for line in raw.decode('utf-8').splitlines()))


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('mirror', type=Path, help='Fresh authorized git clone --mirror')
    p.add_argument('output', type=Path, help='New directory on private local storage')
    a = p.parse_args()
    repo, out = a.mirror.resolve(), a.output.resolve()
    if out.exists() or out.is_relative_to(repo) or repo.is_relative_to(out):
        p.error('Output must be a new directory separate from the source')
    if git(repo, 'rev-parse', '--is-bare-repository').strip() != b'true':
        p.error('Use an authorized bare mirror, not a partial worktree')
    if git(repo, 'rev-parse', '--is-shallow-repository').strip() != b'false':
        p.error('Shallow history is not a valid backup')
    before = refs(repo)
    if not before:
        p.error('No refs to back up')
    head = git(repo, 'symbolic-ref', '-q', 'HEAD').decode().strip()
    if head not in before:
        p.error('HEAD must point to a captured ref')
    git(repo, 'fsck', '--full', '--no-dangling')
    out.mkdir(mode=0o700, parents=False, exist_ok=False)
    try:
        bundle = out / 'history.bundle'
        git(repo, 'bundle', 'create', str(bundle), '--all')
        if refs(repo) != before or git(repo, 'symbolic-ref', '-q', 'HEAD').decode().strip() != head:
            raise RuntimeError('Source refs changed during backup')
        with tempfile.TemporaryDirectory() as tmp:
            restore = Path(tmp) / 'restored.git'
            subprocess.run(['git', 'init', '--bare', '--quiet', str(restore)], check=True)
            git(restore, 'bundle', 'verify', str(bundle))
            git(restore, 'fetch', '--no-tags', str(bundle), '+refs/*:refs/*')
            for name, value in before.items():
                if value['symref']:
                    git(restore, 'symbolic-ref', name, value['symref'])
            git(restore, 'symbolic-ref', 'HEAD', head)
            if refs(restore) != before:
                raise RuntimeError('Restored refs differ from source')
            git(restore, 'fsck', '--full', '--no-dangling')
        manifest = {'head': head, 'refs': before, 'bundle_sha256': digest(bundle),
                    'restored_ref_count': len(before), 'restore_verified': True,
                    'limitations': 'Git objects and captured refs only; LFS payloads, submodule repositories, issues, PRs, release assets, settings and secrets require separate preservation.'}
        (out / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(f'PASS: {len(before)} refs restored exactly; SHA-256 {manifest["bundle_sha256"]}')
        print('Private local backup only. Do not upload the bundle or archive source based on this check alone.')
    except BaseException:
        (out / 'INCOMPLETE').write_text('Restore verification did not complete. Do not use as a verified backup.\n', encoding='utf-8')
        raise


if __name__ == '__main__':
    main()
