#!/usr/bin/env python3
"""Fail-closed access preflight for same-owner private GitHub repositories."""
import argparse
import json
import re
import subprocess

ROLES = {'pull': 0, 'read': 0, 'triage': 1, 'push': 2, 'write': 2, 'maintain': 3, 'admin': 4}


def api(endpoint, pages=False):
    args = ['gh', 'api', '--method', 'GET', endpoint]
    if pages:
        args += ['--paginate', '--slurp']
    data = json.loads(subprocess.check_output(args, text=True))
    if pages:
        if not isinstance(data, list) or any(not isinstance(x, list) for x in data):
            raise ValueError('Unexpected paginated response')
        return [item for page in data for item in page]
    return data


def access(repo, fetch=api):
    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', repo):
        raise ValueError('Use owner/repository')
    base = 'repos/' + repo
    meta = fetch(base)
    if meta.get('visibility') != 'private' or meta.get('private') is not True:
        raise ValueError('Only private repositories are supported')
    if meta.get('owner', {}).get('type') != 'User' or meta.get('permissions', {}).get('admin') is not True:
        raise ValueError('Personal repositories and authenticated admin access required')
    owner = meta['owner']['login'].casefold()
    users = {owner: ROLES['admin']}
    for item in fetch(base + '/collaborators?affiliation=all&per_page=100', True):
        login = item['login'].casefold()
        role = item.get('role_name')
        if role not in ROLES:
            raise ValueError('Unknown collaborator role')
        if login in users and users[login] != ROLES[role]:
            raise ValueError('Inconsistent collaborator role')
        users[login] = ROLES[role]
    invitations = fetch(base + '/invitations?per_page=100', True)
    return owner, users, invitations


def compare(source, target):
    so, su, _ = source
    to, tu, pending = target
    if so != to:
        raise ValueError('Different repository owners')
    if pending:
        raise ValueError('Target has pending collaborator invitations')
    if any(login not in su or role > su[login] for login, role in tu.items()):
        raise ValueError('Target would broaden collaborator access')
    return {'source_accounts': len(su), 'target_accounts': len(tu), 'target_pending_invitations': 0}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source')
    p.add_argument('target')
    a = p.parse_args()
    if a.source.casefold() == a.target.casefold():
        p.error('Source and target must differ')
    report = compare(access(a.source), access(a.target))
    print(json.dumps(report, sort_keys=True))
    print('PASS: collaborator snapshot only; recheck immediately before transfer.')
    print('Not copyright clearance. Independently review license, GitHub Apps, Actions, deploy keys, forks and other access paths before moving restricted content.')


if __name__ == '__main__':
    main()
