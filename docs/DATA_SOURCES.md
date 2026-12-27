# Data sources

Fact sheet for every raw file in `data/`. The *why* is in `docs/adr/001-data-sources.md`; what every field means is in `docs/DATA_DICTIONARY.md`.
Raw files are never edited. To check a file is untouched: `shasum -a 256 data/<file>`.

## 1. Quran text: `data/quran-uthmani.txt`
| | |
|---|---|
| Source | Tanzil Project, https://tanzil.net/download/ |
| Version | Uthmani, v1.1 (Feb 2021) |
| Downloaded | 2026-12-22 |
| Options | Text (with aya numbers); pause marks ✓, sajdah signs ✓, tatweel below superscript alef ✓, rub-el-hizb ✗, sequential tanweens ✗ |
| Format | `sura|aya|text`, UTF-8, 6,236 verse lines + license footer (`#` lines) |
| License | Creative Commons Attribution 3.0 + Tanzil terms: verbatim only, no changes, credit "Tanzil Project" + link to tanzil.net, keep copyright notice |
| SHA-256 | `6933e133dd56db778c801bf738848454e43648105a151e8d84d86a7cae39ec5f` |

## 2. Morphology: `data/quranic-corpus-morphology-0.4.txt`
| | |
|---|---|
| Source | Quranic Arabic Corpus (Kais Dukes, Univ. of Leeds), https://corpus.quran.com/download/ |
| Version | v0.4 (file dated 2011-05-01) |
| Downloaded | 2026-12-22 |
| Download | Published as `quranic-corpus-morphology-0.4.zip`, containing one file. Extracted unchanged on 2026-12-26; the repo stores the extracted `.txt` (see `adr/003-store-qac-as-txt.md`) |
| Contents | Tab-separated `LOCATION FORM TAG FEATURES`, one row per word segment (128,219 rows; 77,429 words per QAC FAQ), Buckwalter transliteration, license header in lines 1–56 |
| License | GNU GPL + terms: verbatim only, no changes, credit "Quranic Arabic Corpus" + link to corpus.quran.com, keep copyright notice. FAQ: non-commercial, research use, citation requested |
| Permission | Email to sckd@leeds.ac.uk on 2026-12-22 bounced (550 5.4.1, address no longer exists). Proceeding under the file header's terms |
| SHA-256 (`.txt`, in repo) | `a1d12923815341face765083805d2148ed2d9f5cc3f7d6665219d887675d8c46` |
| SHA-256 (`.zip`, as downloaded) | `fda26f87cc58b42fc992a3ad666a562805b636f34bcecb46326d048337ca7999`. To verify the chain: download the zip from corpus.quran.com, check this hash, then `unzip -p <zip> \| shasum -a 256` gives the `.txt` hash above |

## 3. Metadata: `data/quran-data.xml`
| | |
|---|---|
| Source | Tanzil Project, "Quran Metadata" page (linked from https://tanzil.net/download/) |
| URL | https://tanzil.net/res/text/metadata/quran-data.xml |
| Version | v1.0, © 2008–2009 Tanzil.info |
| Downloaded | 2026-12-23 |
| Contents | Surahs (ayah count, start index, Arabic/translit/English name, Meccan/Medinan, revelation order, rukus), juz, hizb, manzil, ruku, page, sajda. UTF-8 XML, data in attributes |
| License | Creative Commons Attribution 3.0 |
| SHA-256 | `8867c1d88191472adec9db694b3cd9f135b1a2ef580574d32cf888dcb22c5c7a` |

## Not used (yet)
- **Translations (EN/UR):** each has its own copyright; check the license before ingesting (M7).
- **QAC word-by-word English** (website only, partly based on copyrighted translations): do not scrape.
