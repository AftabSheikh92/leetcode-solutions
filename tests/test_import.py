"""Regression tests for the README-preserving submission importer."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COUNT = '<!-- LEETCODE:COUNT:START -->'
COUNT_END = '<!-- LEETCODE:COUNT:END -->'
TABLES = '<!-- LEETCODE:TABLES:START -->'
TABLES_END = '<!-- LEETCODE:TABLES:END -->'


def outside_generated(text):
    for start, end in ((COUNT, COUNT_END), (TABLES, TABLES_END)):
        text = re.sub(re.escape(start) + r'.*?' + re.escape(end),
                      start + end, text, flags=re.DOTALL)
    return text


class ImportTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for name in ('README.md', 'index.json', 'import.py'):
            shutil.copy2(ROOT / name, self.root / name)
        self.readme = self.root / 'README.md'
        self.index = self.root / 'index.json'
        self.before_count = len({r['number'] for r in json.loads(self.index.read_text()).values()})
        self.row = dict(number=999999, slug='test-only', lang='cpp', difficulty='Hard',
                        status='Accepted', id=999999999999, code='// disposable test fixture\n')

    def run_import(self, data):
        return subprocess.run([sys.executable, str(self.root / 'import.py')],
                              input=json.dumps(data), text=True, capture_output=True)

    def snapshot(self):
        return {str(p.relative_to(self.root)): p.read_bytes()
                for p in self.root.rglob('*') if p.is_file()}

    def test_empty_import_preserves_all_files(self):
        before = self.snapshot()
        result = self.run_import([])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.snapshot(), before)

    def test_addition_preserves_custom_content_and_diagram_and_repeats(self):
        original = '# Customized portfolio\n\n![badge](example.svg)\n\n' + self.readme.read_text()
        original += '\nCustom footer\n'
        self.readme.write_text(original)
        result = self.run_import([self.row])
        self.assertEqual(result.returncode, 0, result.stderr)
        updated = self.readme.read_text()
        self.assertEqual(outside_generated(original), outside_generated(updated))
        self.assertIn(f'{self.before_count + 1} solved problems', updated)
        self.assertIn('| 999999 | [Test Only]', updated)
        self.assertEqual(json.loads(self.index.read_text())['999999/cpp']['slug'], 'test-only')
        self.assertEqual((self.root / 'Hard/999999-test-only/cpp.cpp').read_text(), self.row['code'])
        before = self.snapshot()
        result = self.run_import([self.row])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.snapshot(), before)

    def test_bad_markers_leave_files_unchanged(self):
        original = self.readme.read_text()
        invalid = [
            original.replace(COUNT_END, ''),
            original.replace(TABLES, TABLES + '\n' + TABLES),
            original.replace(COUNT_END, '').replace('<!-- GITDIAGRAM:END -->',
                '<!-- GITDIAGRAM:END -->\n' + COUNT_END),
            original.replace('<!-- GITDIAGRAM:END -->', ''),
        ]
        for text in invalid:
            with self.subTest(text=text[:60]):
                self.readme.write_text(text)
                before = self.snapshot()
                result = self.run_import([self.row])
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(self.snapshot(), before)

    def test_crlf_preserved(self):
        original = self.readme.read_bytes().replace(b'\n', b'\r\n')
        self.readme.write_bytes(original)
        result = self.run_import([])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.readme.read_bytes(), original)

    def test_missing_readme_creates_marked_template(self):
        self.readme.unlink()
        result = self.run_import([])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(COUNT, self.readme.read_text())
        self.assertIn(TABLES, self.readme.read_text())


if __name__ == '__main__':
    unittest.main()
