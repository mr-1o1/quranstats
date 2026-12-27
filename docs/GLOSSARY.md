# Glossary

Every term or abbreviation used in this project, in one line. Add a line whenever you meet a new one.
For plain-language explanations with examples, see [`CONCEPTS.md`](CONCEPTS.md).
For every number and field in the data (juz, hizb, page, QAC codes), see [`DATA_DICTIONARY.md`](DATA_DICTIONARY.md).

## Project process
| Term | Meaning |
|---|---|
| **M0, M1, …** | Milestone: a roadmap stage (see `CLAUDE.md`). M0 = Kickoff, M1 = Data, M2 = Database… |
| **Ticket / Issue** | One unit of work inside a milestone, tracked as a GitHub Issue (#1, #2…). |
| **ADR** | Architecture Decision Record: one file per technical decision, in `docs/adr/NNN-title.md`. Format: Context → Options → Decision → Consequences. |
| **LOG.md** | `private/LOG.md` (not public): my own-words notes. A ticket is done only once its entry is written. |
| **Meeting log** | `private/meetings/YYYY-MM-DD.md` (not public): what happened in each session. |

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
| **Lemma** | The dictionary entry a word belongs to: كِتَٰبُ، كِتَٰبِ، كِتَٰبَ all → lemma كِتَٰب. Like *ran, runs* → *run*. |
| **Morphology** | The study of a word's parts (prefix, stem, suffix) and what each adds. The QAC file is our morphology data. |
| **Case** | A noun's role in the sentence, shown by its last vowel: NOM (-u), ACC (-a), GEN (-i). |
| **POS** | Part of speech: noun (N), verb (V), preposition (P), adjective (ADJ), proper noun (PN)… |
| **Segment** | A piece of a word in QAC: بِسْمِ = `bi` (prefix) + `somi` (stem). Location `(surah:ayah:word:segment)`. |
| **Buckwalter** | A swap table: each Arabic letter/mark ↔ one English keyboard character, so Arabic can be stored as plain text and converted back exactly. `bisomi` = بِسْمِ. Used by the QAC file. See CONCEPTS section 8. |
| **Normalization** | Simplifying text for search (strip diacritics, unify alef forms). Only in derived columns, never on the source. |

## Text encoding
| Term | Meaning |
|---|---|
| **UTF-8** | The standard way to store text as bytes. Arabic letters take 2 bytes each. |
| **Mojibake** | Garbled text from decoding bytes with the wrong encoding (`Ø§` instead of ا). The data is fine; the reader is wrong. |
