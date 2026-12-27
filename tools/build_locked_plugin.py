#!/usr/bin/env python3
"""Build a reproducible skills-only pilot package from an explicit source lock."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
from zipfile import ZipFile, ZipInfo, ZIP_STORED


def require(condition, message):
    if not condition:
        raise ValueError(message)


def json_bytes(value):
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + '\n').encode('utf-8')


def safe_path(value):
    path = PurePosixPath(value)
    require(not path.is_absolute() and '..' not in path.parts and '\\' not in value
            and str(path) == value and value not in ('', '.'), f'Unsafe path: {value}')
    return path


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def build(lock_path, sources, output):
    lock = json.loads(lock_path.read_text(encoding='utf-8'))
    require(lock['schema_version'] == 1, 'Unsupported lock schema')
    name, version, skill = (lock[key] for key in ('name', 'version', 'skill'))
    require(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) and len(name) <= 64, 'Invalid name')
    require(re.fullmatch(r'(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)', version), 'Invalid pilot version')
    require(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', skill), 'Invalid skill name')
    prefix = f'skills/{skill}/'
    expected_paths = {'plugin.json', prefix + 'SKILL.md', prefix + 'references/pilot-method.md'}
    if name == 'game-development-method':
        expected_paths.add(prefix + 'references/game-design-pilot.md')
    mapping = lock['method_sources']
    require(set(mapping) == expected_paths, 'Unexpected source inventory')
    files = {}
    for dest, source in mapping.items():
        safe_path(dest)
        repo = source['repository'].removeprefix('https://github.com/Oxelio/')
        require(repo in {'game-design-method', 'game-development-method'} and
                source['repository'] == f'https://github.com/Oxelio/{repo}', 'Unknown source repository')
        require(re.fullmatch(r'[0-9a-f]{40}', source['commit']), 'Invalid pinned revision')
        data = (sources / repo / safe_path(source['path'])).read_bytes()
        git_blob = hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()
        require(git_blob == source['git_blob'], f'Source differs from lock: {repo}/{source["path"]}')
        data.decode('utf-8')
        files[dest] = data
    manifest = json.loads(files['plugin.json'])
    interface = manifest['extensions']['com.openai']['interface']
    require(manifest['$schema'] == 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json', 'Wrong schema')
    require((manifest['name'], manifest['version']) == (name, version), 'Wrong manifest identity/version')
    require(0 < len(interface['shortDescription']) <= 30, 'Invalid subtitle')
    require(interface['category'] in {'Creativity', 'Developer Tools'}, 'Invalid category')
    prompts = interface['defaultPrompt']
    require(isinstance(prompts, list) and 1 <= len(prompts) <= 3 and all(isinstance(p, str) and 0 < len(p) <= 128 for p in prompts), 'Invalid prompts')
    # The current pilots have simple frontmatter with two scalar fields.
    header = files[prefix + 'SKILL.md'].decode().split('---', 2)
    require(len(header) == 3 and not header[0] and re.fullmatch(r'\nname: ' + skill + r'\ndescription: [^\n]+\n', header[1]), 'Invalid skill metadata')
    for link in re.findall(r'\[[^\]]+\]\((references/[^)]+)\)', header[2]):
        require(prefix + link in files, f'Missing reference: {link}')
    # The legacy overlay is derived, not a second editable manifest.
    compatibility = {key: manifest[key] for key in ('name', 'version', 'description', 'author', 'repository')}
    compatibility.update(interface=interface, keywords=manifest.get('keywords', []), skills='./skills')
    files['.codex-plugin/plugin.json'] = json_bytes(compatibility)
    provenance = {
        'schema_version': 1,
        'status': 'experimental-pilot',
        'version': version,
        'method_sources': mapping,
        'sem_baseline': lock['sem_baseline'],
        'generated_files': {'.codex-plugin/plugin.json': 'Derived from plugin.json; host may normalize account metadata.'},
        'files': {path: sha256(data) for path, data in sorted(files.items())},
    }
    files['provenance.json'] = json_bytes(provenance)
    output.mkdir(parents=True, exist_ok=True)
    archive = output / f'{name}-{version}.zip'
    with ZipFile(archive, 'w', compression=ZIP_STORED) as z:
        for path, data in sorted(files.items()):
            info = ZipInfo(path, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, data)
    with ZipFile(archive) as z:
        require(z.testzip() is None and set(z.namelist()) == set(files), 'Invalid archive inventory')
        require(all(z.read(path) == data for path, data in files.items()), 'Archive content differs')
    print(f'{archive}: {sha256(archive.read_bytes())} ({len(files)} files)')
    return archive


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lock', type=Path, required=True)
    parser.add_argument('--sources', type=Path, required=True, help='Parent of the locked repository snapshots')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    build(args.lock, args.sources, args.output)
