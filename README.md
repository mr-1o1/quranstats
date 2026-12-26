# QuranStats

A neutral, verifiable tool for quantitative facts about the Quran's text: word counts, locations,
roots, lemmas and grammar. No interpretation, just numbers, each traceable to its source.

**Status:** M0, Kickoff (pre-alpha). Target: [quranstats.com](https://quranstats.com).

## Quick start
Requires [uv](https://docs.astral.sh/uv/).
```bash
git clone https://github.com/mr-1o1/quranstats.git
cd quranstats
uv sync          # installs Python 3.11 + exact dependency versions from uv.lock
```

## Repository layout
```
data/            raw source files, unmodified (see docs/DATA_SOURCES.md)
src/quranstats/  Python package
docs/
  PRODUCT_BRIEF.md   what we're building and why
  DATA_SOURCES.md    every source file: version, licence, checksum
  GLOSSARY.md        terms and abbreviations
  adr/               architecture decisions (ADR-001 data, ADR-002 stack)
  learning/LOG.md    learning notes per ticket
  meetings/          session logs
```

## Data and credits
- **Quran text:** [Tanzil Project](https://tanzil.net), Uthmani v1.1, licensed CC BY 3.0.
  Used verbatim; the text is never modified.
- **Morphology:** [Quranic Arabic Corpus](https://corpus.quran.com) v0.4 by Kais Dukes,
  University of Leeds, licensed GNU GPL with terms of use. Used unmodified, non-commercially.
- **Metadata:** [Tanzil Project](https://tanzil.net), Quran Metadata v1.0, CC BY 3.0.

Full details, licence terms and checksums: [`docs/DATA_SOURCES.md`](docs/DATA_SOURCES.md).

## Roadmap
M0 Kickoff → M1 Data → M2 Database → M3 API → M4 UI → M5 Production (live) → M6 Hardening →
M7 Semantic & cross-language search. Tracked as GitHub milestones.

## Licence
Code: [GNU AGPL-3.0-or-later](LICENSE). Data files in `data/` keep their original licences (see above).

## Citing
If you use QuranStats in research, please cite it. Use GitHub's "Cite this repository" button
(see [`CITATION.cff`](CITATION.cff)), and also cite the Tanzil Project and the Quranic Arabic Corpus.
