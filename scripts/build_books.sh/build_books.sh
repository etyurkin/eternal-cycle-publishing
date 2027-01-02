#!/usr/bin/env bash
# Build PDF and EPUB editions of every book source into dist/.
# Requires: pandoc, xelatex (PDF), poppler-utils, file, unzip (checks).
# Usage: bash scripts/build_books.sh
set -u
cd "$(dirname "$0")/.." || exit 1
mkdir -p dist build-logs
failures=0
built=0
shopt -s nullglob
for src in sources/*/*.md sources/*/*/*.md books/ideas/open-state/*.md; do
  base="$(basename "$src" .md)"
  case "$base" in README*) continue ;; esac
  case "$src" in
    books/ideas/open-state/*) prefix="open-state-" ;;
    sources/*/*/*) prefix="$(basename "$(dirname "$src")")-" ;;
    *) prefix="" ;;
  esac
  echo "::group::$src"
  for fmt in pdf epub; do
    out="dist/${prefix}${base}.${fmt}"
    log="build-logs/${prefix}${base}.${fmt}.log"
    if [ "$fmt" = pdf ]; then
      pandoc "$src" --from=markdown --resource-path="$(dirname "$src")" --pdf-engine=xelatex --toc --toc-depth=2 -V geometry:margin=2.5cm -V mainfont="DejaVu Serif" -V sansfont="DejaVu Sans" -V monofont="DejaVu Sans Mono" -V colorlinks=true -o "$out" >"$log" 2>&1
    else
      pandoc "$src" --from=markdown --resource-path="$(dirname "$src")" --toc --toc-depth=2 -o "$out" >"$log" 2>&1
    fi
    status=$?
    cat "$log"
    if [ "$status" -ne 0 ] || [ ! -s "$out" ]; then
      echo "::error file=$src::Failed to build $out (exit $status); see build-logs artifact"
      failures=$((failures + 1))
    else
      built=$((built + 1))
      ls -lh "$out"
    fi
  done
  echo "::endgroup::"
done
echo "Built files: $built; failures: $failures"
if [ -n "${GITHUB_STEP_SUMMARY:-}" ]; then
  echo "Built files: $built; failures: $failures" >> "$GITHUB_STEP_SUMMARY"
  ls -lh dist >> "$GITHUB_STEP_SUMMARY" || true
fi
bad=0
for f in dist/*.pdf; do
  echo "== $f"
  file "$f"
  pdfinfo "$f" | grep -E '^(Pages|Page size|File size):' || bad=1
  pdftotext "$f" - 2>/dev/null | head -c 500
  echo
done
for f in dist/*.epub; do
  echo "== $f"
  file "$f"
  unzip -t "$f" | tail -1 || bad=1
done
[ "$built" -gt 0 ] && [ "$failures" -eq 0 ] && [ "$bad" -eq 0 ]
