#!/bin/sh
# Local build: rebuild PDF/EPUB only for books whose MD changed.
# Usage: scripts/build-changed-books.sh [git-range]   e.g. HEAD~1..HEAD
set -eu
RANGE="${1:-HEAD~1..HEAD}"
changed=$(git diff --name-only "$RANGE" -- 'sources/*/book_*.md' || true)
[ -n "$changed" ] || { echo "No book MD changed in $RANGE"; exit 0; }
echo "$changed" | while read -r f; do
  book=$(echo "$f" | cut -d/ -f2); lang=$(basename "$f" .md | sed 's/book_//')
  mkdir -p "build/$book"
  pandoc "$f" -o "build/$book/book_$lang.epub"
  pandoc "$f" --pdf-engine=xelatex -o "build/$book/book_$lang.pdf" || echo "PDF failed for $f (EPUB built)"
  echo "built $book $lang"
done
