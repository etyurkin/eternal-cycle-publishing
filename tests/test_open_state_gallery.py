import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from catalog_common import validate_tree
import build_gallery

class OpenStateTest(unittest.TestCase):
    def test_validate_tree_allows_open_state_md(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            p = root / "books/ideas/open-state/Open_State_RU.md"
            p.parent.mkdir(parents=True); p.write_text("# x")
            validate_tree(root, [])  # must not raise
            bad = root / "books/ideas/open-state/evil.pdf"
            bad.write_bytes(b"%PDF-")
            with self.assertRaises(ValueError):
                validate_tree(root, [])

    def test_open_state_cards_present(self):
        cards = build_gallery.open_state_cards()
        self.assertEqual({c["language"] for c in cards}, {"ru", "en", "fr", "es"})
        self.assertTrue(all(c["id"] == "open-state" for c in cards))

    def test_render_sorts_by_updated_desc_and_shows_open_state(self):
        books = [
            {"id": "old", "language": "en", "title": "Old", "note": "n",
             "description": "d", "cover": "assets/covers/old.jpg",
             "files": {"pdf": "books/x/old.pdf", "epub": "books/x/old.epub"},
             "updated": "2026-01-01"},
            {"id": "new", "language": "en", "title": "New", "note": "n",
             "description": "d", "cover": "assets/covers/new.jpg",
             "files": {"pdf": "books/x/new.pdf", "epub": "books/x/new.epub"},
             "updated": "2027-01-01"},
        ] + [c for c in build_gallery.open_state_cards() if c["language"] == "en"]
        with tempfile.TemporaryDirectory() as d:
            src = Path(d)
            for rel in ("books/x/old.pdf", "books/x/old.epub",
                        "books/x/new.pdf", "books/x/new.epub"):
                f = src / rel; f.parent.mkdir(parents=True, exist_ok=True)
                f.write_bytes(b"x" * 2048)
            html = build_gallery.render("en", books, src, "/")
        self.assertIn("Open State", html)
        self.assertLess(html.index('id="new"'), html.index('id="old"'))
        self.assertIn("sort", html.lower())

if __name__ == "__main__":
    unittest.main()
