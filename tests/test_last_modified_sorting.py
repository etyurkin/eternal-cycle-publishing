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

    def test_bulk_md_source_import_does_not_bump_catalog_book(self):
        # Regression (2 Jan 2027): Open State chapter 23 landed 1 Jan 15:56Z,
        # then MD sources for every catalog book were bulk-imported at
        # 18:56/18:58Z. Counting that import as an update pushed all 17
        # catalog books above Open State (18th), though none of them changed.
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / 'src'
            (src / 'sources' / 'catalog').mkdir(parents=True)
            (src / 'books' / 'ideas' / 'open-state').mkdir(parents=True)
            git(src, 'init', '-q')
            (src / 'catalog.pdf').write_text('pdf')
            git(src, 'add', '.')
            git(src, 'commit', '-qm', 'catalog edition',
                date='2026-12-22T10:00:00+00:00')
            open_md = src / 'books' / 'ideas' / 'open-state' / 'Open_State_EN.md'
            open_md.write_text('v1')
            git(src, 'add', '.')
            git(src, 'commit', '-qm', 'open state source',
                date='2027-01-01T12:54:00+00:00')
            open_md.write_text('v1 + chapter 23')
            git(src, 'add', '.')
            git(src, 'commit', '-qm', 'chapter 23',
                date='2027-01-01T15:56:38+00:00')
            (src / 'sources' / 'catalog' / 'book_en.md').write_text('imported')
            git(src, 'add', '.')
            git(src, 'commit', '-qm', 'bulk MD source import',
                date='2027-01-01T18:58:44+00:00')

            catalog = {'id': 'catalog', 'language': 'en',
                       'files': {'pdf': 'catalog.pdf'}}
            open_state = {'id': 'open-state', 'language': 'en', 'files': {},
                          'source_path':
                          'books/ideas/open-state/Open_State_EN.md'}
            catalog_updated = build_gallery.last_modified(src, catalog)
            open_updated = build_gallery.last_modified(src, open_state)

            self.assertTrue(catalog_updated.startswith('2026-12-22'),
                            catalog_updated)
            self.assertTrue(open_updated.startswith('2027-01-01T15:56'),
                            open_updated)
            ordered = sorted(
                [catalog | {'updated': catalog_updated},
                 open_state | {'updated': open_updated}],
                key=lambda b: b['updated'], reverse=True)
            self.assertEqual([b['id'] for b in ordered],
                             ['open-state', 'catalog'])

            # A real later edit of the imported MD source does bump the book.
            (src / 'sources' / 'catalog' / 'book_en.md').write_text('edited')
            git(src, 'add', '.')
            git(src, 'commit', '-qm', 'edit catalog source',
                date='2027-01-03T10:00:00+00:00')
            self.assertTrue(
                build_gallery.last_modified(src, catalog)
                .startswith('2027-01-03'))


if __name__ == '__main__':
    unittest.main()
