"""Isolated packaging regressions: these do not test assistant behavior."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from build_locked_plugin import build, expected_sources, json_bytes, safe_path
from verify_pilot_releases import git_blob, verify_payload


class LockedBuilderTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.sources = self.root / 'sources'
        self.output = self.root / 'out'
        self.lock_path = self.root / 'lock.json'
        self.name = 'game-development-method'
        self.skill = 'game-development'
        self.version = '0.2.0'
        self.prefix = f'skills/{self.skill}/'
        self.mapping = expected_sources(self.name, self.version, self.skill)
        self.lock = dict(schema_version=1, name=self.name, version=self.version, skill=self.skill,
                         method_sources={}, sem_baseline=dict(bundled=False))
        manifest = dict(name=self.name, version=self.version, author={'name': 'Fixture'},
                        repository='https://github.com/Oxelio/' + self.name, description='Fixture',
                        extensions={'com.openai': {'interface': dict(shortDescription='Fixture',
                            category='Developer Tools', defaultPrompt=['Fixture prompt'])}})
        manifest['$schema'] = 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json'
        links = '\n'.join(f'[Reference]({p.removeprefix(self.prefix)})' for p in self.mapping if '/references/' in p)
        for dest, (repo, path) in self.mapping.items():
            if dest == 'plugin.json':
                data = json_bytes(manifest)
            elif dest.endswith('SKILL.md'):
                data = (f'---\nname: {self.skill}\ndescription: Fixture skill\n---\n\n' + links + '\n').encode()
            else:
                data = f'# Fixture {path}\n'.encode()
            target = self.sources / repo / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            self.lock['method_sources'][dest] = dict(repository=f'https://github.com/Oxelio/{repo}',
                path=path, commit=('a' if repo == self.name else 'b') * 40, git_blob=git_blob(data))

    def package(self, lock=None, output=None):
        self.lock_path.write_bytes(json_bytes(self.lock if lock is None else lock))
        with contextlib.redirect_stdout(io.StringIO()):
            return build(self.lock_path, self.sources, output or self.output)

    def rejected(self, lock, message):
        with self.assertRaisesRegex(ValueError, message):
            self.package(lock)
        self.assertFalse(self.output.exists(), 'Invalid build must not write an archive')

    def test_inventory_and_reproducibility(self):
        first = self.package()
        second = self.package(output=self.root / 'again')
        self.assertEqual(first.read_bytes(), second.read_bytes())
        with ZipFile(first) as z:
            self.assertEqual(len(z.namelist()), 10)
            manifest = json.loads(z.read('plugin.json'))
            compatibility = json.loads(z.read('.codex-plugin/plugin.json'))
            self.assertEqual(compatibility['version'], manifest['version'])
            self.assertEqual(compatibility['interface'], manifest['extensions']['com.openai']['interface'])
        verify_payload(first, self.lock)

    def test_missing_reference(self):
        self.lock['method_sources'].pop(self.prefix + 'references/artifact-contracts.md')
        self.rejected(self.lock, 'Unexpected source inventory')

    def test_unexpected_reference(self):
        self.lock['method_sources'][self.prefix + 'references/extra.md'] = {}
        self.rejected(self.lock, 'Unexpected source inventory')

    def test_wrong_repository(self):
        self.lock['method_sources']['plugin.json']['repository'] = 'https://github.com/Oxelio/game-design-method'
        self.rejected(self.lock, 'Unexpected source mapping')

    def test_wrong_path(self):
        self.lock['method_sources']['plugin.json']['path'] = 'README.md'
        self.rejected(self.lock, 'Unexpected source mapping')

    def test_mixed_revision(self):
        self.lock['method_sources'][self.prefix + 'SKILL.md']['commit'] = 'c' * 40
        self.rejected(self.lock, 'Mixed source revisions')

    def test_invalid_revision(self):
        self.lock['method_sources']['plugin.json']['commit'] = 'main'
        self.rejected(self.lock, 'Invalid pinned revision')

    def test_bad_digest(self):
        self.lock['method_sources']['plugin.json']['git_blob'] = '0' * 40
        self.rejected(self.lock, 'Source differs from lock')

    def test_modified_bytes(self):
        (self.sources / self.name / 'design/pilot-method.md').write_bytes(b'tampered')
        self.rejected(self.lock, 'Source differs from lock')

    def test_unsupported_version(self):
        self.lock['version'] = '0.3.0'
        self.rejected(self.lock, 'Unsupported pilot release')

    def test_skill_reference_link_missing(self):
        dest = self.prefix + 'SKILL.md'
        source = self.lock['method_sources'][dest]
        path = self.sources / self.name / source['path']
        data = path.read_bytes().replace(b'[Reference](references/artifact-contracts.md)\n', b'')
        path.write_bytes(data)
        source['git_blob'] = git_blob(data)
        self.rejected(self.lock, 'Skill reference inventory mismatch')

    def test_manifest_version_mismatch(self):
        path = self.sources / self.name / 'plugin/plugin.json'
        manifest = json.loads(path.read_bytes())
        manifest['version'] = '0.1.1'
        data = json_bytes(manifest)
        path.write_bytes(data)
        self.lock['method_sources']['plugin.json']['git_blob'] = git_blob(data)
        self.rejected(self.lock, 'Wrong manifest identity/version')

    def test_design_has_no_development_dependency(self):
        for version, count in [('0.1.1', 3), ('0.2.0', 4)]:
            mapping = expected_sources('game-design-method', version, 'game-design')
            self.assertEqual(len(mapping), count)
            self.assertTrue(all(repo == 'game-design-method' for repo, _ in mapping.values()))

    def test_unsafe_paths(self):
        for path in ('../escape', '/absolute', 'x/../y', 'x\\y', './x', 'x//y', ''):
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, 'Unsafe path'):
                safe_path(path)


if __name__ == '__main__':
    unittest.main()
