# QuranStats: Product Brief

## One line
A neutral, verifiable tool that shows what is *in* the Quran's text: counts, locations, roots,
lemmas and grammar, with every number traceable to its source.

## Problem
Quran word statistics circulate widely ("word X appears N times"), but they rarely say **how** they
were counted: which text edition, whether prefixes like و / ال count, or whether it's word forms or roots.
Different methods give different numbers, and readers can't check them. Existing corpus sites hold
rich data but aren't built for quick quantitative questions, or for citing exact numbers.

## Who it's for
1. **Researchers** (linguistics, NLP, Islamic studies) who need exact, citable counts with a stated method.
2. **Students and learners of Quranic Arabic** exploring roots and word families.
3. **Developers** who want a clean API over Quranic text data (later).

## v0.1: the single feature
Search a word → see:
- how many times it occurs (exact form, and by lemma / root),
- every location (surah:ayah:word), with the verse text,
- its root, lemma and part of speech,
- the source and method behind each number.

## Principles
- **Neutral:** numbers and provenance only. No interpretation, no rulings, no taking sides.
- **Verbatim text:** the Quran text is never altered; search uses separate normalized columns.
- **Verifiable:** sources are checksummed; the counting rules are documented; a public verification
  page lists the checks the data passes (e.g. 6,236 verses, 77,429 words).
- **Credited:** Tanzil and the Quranic Arabic Corpus are credited and linked wherever their data is shown.

## Non-goals (v0.1)
- Translations, tafsir or meaning (translations come in M7, licence-checked).
- Audio, recitation, or a Quran reader.
- User accounts, monetization, mobile apps.

## Done for v0.1 means
quranstats.com is live with word search and the verification page, running on the Dell server,
with backups.

## Later
Semantic and cross-language search (EN/UR → AR), root explorer, per-surah distributions,
hapax legomena, co-occurrence, KWIC concordance, public API.
