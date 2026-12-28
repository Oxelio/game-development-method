#!/usr/bin/env python3
"""Rebuild reviewed historical pilot distributions and check their published receipts."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
from zipfile import ZipFile

from build_locked_plugin import build, expected_sources, json_bytes, require, sha256

# Regression expectations derived from the historical release receipts and Git locks.
# These are test fixtures, not a second editable release definition.
RELEASES = (
    ('game-design-method', '0.1.1', 'bcc7990b9e0a4ebfa5939a8d8b4e0c88f3841fda',
     '464977e7532cb3113099d51ecadb6dbfd19715b1', '5eec760649685fb3deaa92cf8072b6ad6855bee6155f1902cba00a701cb327cc'),
    ('game-development-method', '0.1.1', '98b66b823e98f60d54d905e8bba96ee301dd7bf4',
     'eb9590e25812fce635c844d7fa7e289752a3d7bc', 'b272035554e415da4b37fca522c95a5ab0ae118c35e98119ed1810f757e4360b'),
    ('game-design-method', '0.2.0', '7f3a18449edc2e0352e41df13badf3f150f154f6',
     'b4ff2ff43a427de1026ee73c68f883020823e7ea', '4bf933118863bf703b1c73cf28819a434c8e989ecc07711ab75c72ecb3a17b8d'),
    ('game-development-method', '0.2.0', 'af0846438734590361c2e1ae6e14ca5e2543e2eb',
     '9272515b933adab4afcadd19d9197bdaeaf7bae1', '245d3114a3bc4b4b737d50a61467c9b9c9e3f21a4eda2a53326d4b76d9b33486'),
)


def git_blob(data):
    import hashlib
    return hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()


def git_read(repo, commit, path):
    return subprocess.check_output(['git', '-C', str(repo), 'cat-file', 'blob', f'{commit}:{path}'])


def check_lock(data, name, version, expected_blob):
    require(git_blob(data) == expected_blob, f'Lock blob differs: {name} {version}')
    lock = json.loads(data)
    require((lock['name'], lock['version']) == (name, version), 'Unexpected lock identity')
    expected = expected_sources(name, version, lock['skill'])
    require(set(lock['method_sources']) == set(expected), 'Unexpected lock inventory')
    for dest, (repo, path) in expected.items():
        source = lock['method_sources'][dest]
        require((source['repository'], source['path']) == (f'https://github.com/Oxelio/{repo}', path),
                f'Unexpected lock source mapping: {dest}')
    return lock


def materialize(lock, root, read):
    for dest, (repo, path) in expected_sources(lock['name'], lock['version'], lock['skill']).items():
        source = lock['method_sources'][dest]
        data = read(dest, repo, path, source['commit'])
        require(git_blob(data) == source['git_blob'], f'Source blob differs: {dest}')
        target = root / repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


def verify_payload(archive, lock):
    with ZipFile(archive) as z:
        require(z.testzip() is None, 'Invalid ZIP CRC')
        prov = json.loads(z.read('provenance.json'))
        require(prov['method_sources'] == lock['method_sources'], 'Provenance source lock mismatch')
        require(prov['sem_baseline'] == lock['sem_baseline'], 'SEM baseline mismatch')
        paths = set(lock['method_sources']) | {'.codex-plugin/plugin.json'}
        require(sorted(z.namelist()) == sorted(paths | {'provenance.json'}), 'Archive inventory mismatch')
        require(set(prov['files']) == paths, 'Provenance digest inventory mismatch')
        require(all(sha256(z.read(p)) == prov['files'][p] for p in paths), 'Payload digest mismatch')
        require(all(git_blob(z.read(p)) == s['git_blob'] for p, s in lock['method_sources'].items()),
                'Payload source identity mismatch')


def verify_release(entry, work, repos=None, archives=None):
    name, version, lock_commit, lock_blob, digest = entry
    filename = f'{name}-{version}.zip'
    work.mkdir(parents=True, exist_ok=True)
    sources = work / 'sources'
    if repos is not None:
        data = git_read(repos / name, lock_commit, f'plugin/locks/{version}.json')
        lock = check_lock(data, name, version, lock_blob)
        materialize(lock, sources, lambda _, repo, path, commit: git_read(repos / repo, commit, path))
    else:
        # Offline mode validates original upload bytes against the historical receipts.
        # It reconstructs the exact lock, but cannot independently establish Git membership.
        original = archives / filename
        require(sha256(original.read_bytes()) == digest, f'Original archive differs: {filename}')
        with ZipFile(original) as z:
            prov = json.loads(z.read('provenance.json'))
            skill = name.removesuffix('-method')
            data = json_bytes(dict(schema_version=1, name=name, version=version, skill=skill,
                                   method_sources=prov['method_sources'], sem_baseline=prov['sem_baseline']))
            lock = check_lock(data, name, version, lock_blob)
            materialize(lock, sources, lambda dest, *_: z.read(dest))
        verify_payload(original, lock)
    lock_path = work / 'lock.json'
    lock_path.write_bytes(data)
    first = build(lock_path, sources, work / 'first')
    second = build(lock_path, sources, work / 'second')
    require(first.read_bytes() == second.read_bytes(), f'Nondeterministic build: {filename}')
    require(sha256(first.read_bytes()) == digest, f'Historical receipt differs: {filename}')
    verify_payload(first, lock)
    return first


def verify_all(output, repos=None, archives=None):
    require((repos is None) != (archives is None), 'Choose exactly one input mode')
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        built = {}
        for entry in RELEASES:
            key = entry[:2]
            built[key] = verify_release(entry, root / '-'.join(key), repos, archives)
        for version in ('0.1.1', '0.2.0'):
            with ZipFile(built['game-design-method', version]) as gd, ZipFile(built['game-development-method', version]) as dev:
                for own, imported in [('pilot-method.md', 'game-design-pilot.md')] + ([('artifact-contracts.md', 'artifact-contracts.md')] if version == '0.2.0' else []):
                    require(gd.read('skills/game-design/references/' + own) == dev.read('skills/game-development/references/' + imported),
                            f'Imported design reference differs: {version}/{own}')
        output.mkdir(parents=True, exist_ok=True)
        for archive in built.values():
            shutil.copyfile(archive, output / archive.name)
    print(f'Verified {len(RELEASES)} releases and 3 imported references; input mode: ' + ('Git' if repos is not None else 'offline archives'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--repos', type=Path, help='Parent containing both full Git clones')
    mode.add_argument('--archives', type=Path, help='Directory containing four original upload ZIPs')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    verify_all(args.output, args.repos, args.archives)
