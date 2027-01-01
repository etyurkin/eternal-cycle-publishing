# MD sources / MD-исходники

Open-source MD sources of books already published in this repository as PDF/EPUB.
The PDF/EPUB reader editions stay as they are; these MD files are the sources.
Build is local: `scripts/build-changed-books.sh` rebuilds only books whose
MD changed in a commit range. GitHub Actions workflow file cannot be pushed
through the Muse GitHub App (no workflows permission) — add it via web UI if wanted.

Covers are already in the gallery (`gallery/assets/covers/`) and beside the
reader editions; binary cover files are not duplicated here.
Embedded base64 illustrations were stripped from in-the-margins-of-the-stars
sources (images live in the published editions).

Included (RU+EN unless noted, checked for private data 1 Jan 2027):
kind-man, book-of-side-effects, six-spray-cans, dot-above-the-sand (v2),
in-the-beginning-there-was-a-question, in-the-margins-of-the-stars,
seven-kings-vol-1, seven-kings-vol-2, problems-with-chronology,
standby-mode, while-the-echo-lasts, the-last-don-quixote,
blueprint-we-made-it (EN only, RU source not found),
introduction-to-the-programmers-profession, fishing-the-stream,
code-bites, unconscious-programming.

Open State MD sources live at `books/ideas/open-state/`.
Intent Machines books (philosophy-of-intent-machines) are excluded by the
author's decision. Chapters arrive as thoughts do.
