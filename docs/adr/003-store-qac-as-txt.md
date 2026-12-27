# ADR-003: Store the QAC morphology file extracted (.txt), not as the downloaded .zip
Date: 2026-12-27 · Status: Accepted · Amends: ADR-001 ("raw files are committed to git")

## Context
QAC publishes its morphology as `quranic-corpus-morphology-0.4.zip`, which holds a single file,
`quranic-corpus-morphology-0.4.txt`. ADR-001 committed the zip. In practice we want to open,
search (`grep`) and read the file directly, including on GitHub, and code that reads a plain file is
simpler than code that reads inside a zip.

## Options
- **Keep the zip:** + exactly the published artefact, so its checksum matches QAC's download directly; 1 MB.
  − not readable on GitHub or in an editor; code must unzip on every load.
- **Store the extracted .txt:** + readable everywhere, simplest code, grep-able; − 6.3 MB instead of 1 MB;
  one extra step to prove it matches QAC's download.
- **Store both:** − the same data twice; two files that could drift apart.

## Decision
Store only the extracted `.txt` in `data/`. Record **both** checksums in `docs/DATA_SOURCES.md`
(the zip as downloaded, the .txt as extracted), so the chain from QAC's download to our file can be
verified. The original zip is kept locally in `data/backup/` (not in git).

## Consequences
- Licence unaffected: extracting doesn't modify the content (QAC terms: verbatim, keep the notice;
  the licence header is inside the .txt).
- `src/quranstats/qac.py` (issue #7) reads `data/quranic-corpus-morphology-0.4.txt` directly.
- 6.3 MB is well within comfortable git limits; no Git LFS needed.
