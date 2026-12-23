# Glossary

Every term or abbreviation used in this project, in one line. Add a line whenever you meet a new one.

## Project process
| Term | Meaning |
|---|---|
| **M0, M1, …** | Milestone: a roadmap stage (see `CLAUDE.md`). M0 = Kickoff, M1 = Data, M2 = Database… |
| **Ticket / Issue** | One unit of work inside a milestone, tracked as a GitHub Issue (#1, #2…). |
| **ADR** | Architecture Decision Record: one file per technical decision, in `docs/adr/NNN-title.md`. Format: Context → Options → Decision → Consequences. |
| **LOG.md** | `docs/learning/LOG.md`: my own-words notes. A ticket is done only once its entry is written. |
| **Meeting log** | `docs/meetings/YYYY-MM-DD.md`: what happened in each session. |

## Python tooling
| Term | Meaning |
|---|---|
| **uv** | One tool that installs Python, creates the `.venv` and manages packages. Replaces pip + venv + pyenv. |
| **.venv** | Virtual environment: this project's private copy of Python + packages. Never committed. |
| **pyproject.toml** | What I *want*: project info + dependency ranges (`pandas>=3.1.2`). |
| **uv.lock** | What I *got*: exact versions of every package, including sub-dependencies. Written by uv only. |
| **uv sync --locked** | Install exactly what's in `uv.lock`; fail if it's out of date. Use on the server. |
| **src layout** | Code lives in `src/quranstats/`, so it can be imported as `quranstats.x` from anywhere. |

## Data sources
| Term | Meaning |
|---|---|
| **Tanzil** | tanzil.net: verified Quran text. Verbatim only, credit + link required. |
| **Uthmani** | The Tanzil text type matching the Madina Mushaf script; the Quranic Arabic Corpus is built on it. |
| **QAC** | Quranic Arabic Corpus (corpus.quran.com): morphology (root, lemma, part of speech) per word segment. GPL + terms, non-commercial. |
| **MASAQ / QuranMorph** | Alternative morphology datasets: fallbacks if QAC's license becomes a problem. |
| **Metadata** | `quran-data.xml` from Tanzil: surah names, ayah counts, Meccan/Medinan, juz/page divisions. CC BY 3.0. |
| **Provenance** | Being able to trace every number shown to a source file + the query that produced it. |

## Arabic & linguistics
| Term | Meaning |
|---|---|
| **Root** | The 3–4 core consonants a word family is built from, e.g. ر ح م (rHm) → رحمن، رحيم، رحمة. |
| **Lemma** | The dictionary form of a word. |
| **POS** | Part of speech: noun (N), verb (V), preposition (P), adjective (ADJ), proper noun (PN)… |
| **Segment** | A piece of a word in QAC: بِسْمِ = `bi` (prefix) + `somi` (stem). Location `(surah:ayah:word:segment)`. |
| **Buckwalter** | Writing Arabic with one ASCII character per Arabic character, reversibly: `bisomi` = بِسْمِ. |
| **Normalization** | Simplifying text for search (strip diacritics, unify alef forms). Only in derived columns, never on the source. |

## Text encoding
| Term | Meaning |
|---|---|
| **UTF-8** | The standard way to store text as bytes. Arabic letters take 2 bytes each. |
| **Mojibake** | Garbled text from decoding bytes with the wrong encoding (`Ø§` instead of ا). The data is fine; the reader is wrong. |
