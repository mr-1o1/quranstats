# ADR-001: Data sources for Quran text, morphology and metadata
Date: 2026-12-23 · Status: Accepted · Amended by ADR-003 (QAC stored as extracted .txt)

## Context
QuranStats needs (a) the Quran text, (b) per-word grammar data (root, lemma, part of speech)
and (c) surah info (names, ayah counts, Meccan/Medinan). Constraints:
- the text must be verified and **never altered**;
- licenses must allow use on a free public website;
- every number shown must trace back to a source file (see `docs/DATA_SOURCES.md`).

## Options
**Text**
- Tanzil Uthmani: + verified, standard, the text QAC is built on; − pause marks appear as separate tokens.
- Tanzil Simple: + easier to read and search; − doesn't line up with QAC's tokens.

**Morphology**
- Quranic Arabic Corpus (QAC) v0.4: + manually verified (~99%), widely used, aligned with Tanzil Uthmani;
  − data from 2011, FAQ says non-commercial / research, maintainer unreachable.
- MASAQ: + CC BY 3.0 (allows commercial use); − less widely used, not yet evaluated.
- QuranMorph (Birzeit, 2025): + open source, recent; − new, not yet evaluated.

## Decision
- **Text:** Tanzil Uthmani v1.1, because QAC morphology is built on it, so words line up.
- **Morphology:** QAC v0.4, because it is the most established and matches the text.
- **Metadata:** Tanzil Quran Metadata v1.0 (`quran-data.xml`).
- **Raw files are committed to git** under `data/`: they're small, both licenses allow verbatim
  copies, and it makes the project reproducible from a clone.

## Consequences
- **Attribution:** the UI credits Tanzil (link to tanzil.net) and QAC (link to corpus.quran.com).
  Both copyright notices are kept in the files and reproduced in derived works.
- **Raw files are never edited.** All cleaning/normalization happens in our own derived tables/columns.
- **Non-commercial only.** Monetizing requires QAC permission or switching to MASAQ/QuranMorph (new ADR).
- **Permission email** to QAC (sckd@leeds.ac.uk) bounced on 2026-12-22; we proceed under the
  file header's terms (website use allowed with attribution + link).
- **Accuracy:** grammar numbers inherit QAC's ~1% error; the UI labels them "per QAC v0.4".
- **Pause marks** in the Uthmani text must be handled when tokenizing (M1) so word counts match QAC's 77,429.
