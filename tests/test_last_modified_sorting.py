"""Books must sort by real last-updated time, even from a shallow CI checkout.

Regression: publish.yml uses actions/checkout with the default fetch-depth=1,
so `git log -1 -- <path>` returned the HEAD commit date for every book and
all cards showed the same "Last updated" date; sorting by date did nothing.
"""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import build_gallery


def git(cwd, *args, date=None):
    env = dict(os.environ, GIT_AUTHOR_NAME='T', GIT_AUTHOR_EMAIL='t@t',
               GIT_COMMITTER_NAME='T', GIT_COMMITTER_EMAIL='t@t')
    if date:
        env['GIT_AUTHOR_DATE'] = date
        env['GIT_COMMITTER_DATE'] = date
    subprocess.run(['git', '-C', str(cwd), *args], check=True, env=env,
                   capture_output=True, text=True)


class LastModifiedSortingTests(unittest.TestCase):
    def test_shallow_checkout_still_gets_real_per_book_dates(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / 'src'
            src.mkdir()
            git(src, 'init', '-q')
            (src / 'old.md').write_text('old')
            git(src, 'add', '.')
            git(src, 'commit', '-qm', 'old book', date='2026-11-05T10:00:00+00:00')
            (src / 'new.md').write_text('new')
            git(src, 'add', '.')
            git(src, 'commit', '-qm', 'new book', date='2027-01-01T18:56:00+00:00')

            shallow = Path(tmp) / 'shallow'
            subprocess.run(['git', 'clone', '-q', '--depth', '1',
                            'file://' + str(src), str(shallow)],
                           check=True, capture_output=True, text=True)

            old = {'id': 'old', 'language': 'en', 'files': {}, 'source_path': 'old.md'}
            new = {'id': 'new', 'language': 'en', 'files': {}, 'source_path': 'new.md'}
            old_updated = build_gallery.last_modified(shallow, old)
            new_updated = build_gallery.last_modified(shallow, new)

            self.assertTrue(old_updated.startswith('2026-11-05'), old_updated)
            self.assertTrue(new_updated.startswith('2027-01-01'), new_updated)
            # Full timestamp, not just a day, so same-day books still order.
            self.assertIn('18:56', new_updated)
            ordered = sorted([old | {'updated': old_updated},
                              new | {'updated': new_updated}],
                             key=lambda b: b['updated'], reverse=True)
            self.assertEqual([b['id'] for b in ordered], ['new', 'old'])


if __name__ == '__main__':
    unittest.main()
