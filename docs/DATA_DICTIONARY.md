# Data dictionary: what exactly are we looking at?

This page explains **every number, field and code** in our three data files, in plain language.

- *Why* we have these files and *how words work* (lemma, root…): [`CONCEPTS.md`](CONCEPTS.md)
- Versions, licences, checksums: [`DATA_SOURCES.md`](DATA_SOURCES.md)

**Status column:** ✅ = our code computes it from the file in `data/`, and the named test checks it on every
run (`uv run pytest -v`) · 🔢 = counted from the file but not yet tested, so treat it as provisional
until a test reproduces it.

**What ✅ does and doesn't mean.** It means *our code, reading the source file, gets this number every
time*. It doesn't mean an outside authority confirms it. Where the source itself also publishes the number
(6,236 by Tanzil, 77,429 in QAC's FAQ), the "Where it comes from" column says so. That's the
strongest case: two independent routes to the same number. Numbers like 1,642 roots are *counts we
made*, and they depend on a counting rule (here: distinct QAC spellings). Change the rule, for example
by merging spelling variants, and the number changes.

> **Why the 🔢 mark matters:** this page first said QAC has 1,803 roots. That came from a quick
> search pattern that ran past the end of a line and counted junk. When the real parser and its
> test were written (issue #7), the number turned out to be **1,642**. Provisional numbers are
> wrong until proven right.

---

## 1. The headline numbers

| Number | What it is | Where it comes from | Status |
|---|---|---|---|
| **114** | surahs (chapters) | text + metadata | ✅ `test_tanzil.py::test_surah_count` |
| **6,236** | ayat (verses) in total, in the Kufan count used by Tanzil and the Madina Mushaf | text + metadata; also published by Tanzil | ✅ `test_tanzil.py::test_verse_count`, `::test_metadata_total_is_6236` |
| **86 / 28** | surahs classed Meccan / Medinan | metadata | 🔢 |
| **4,613 / 1,623** | ayat in Meccan / Medinan surahs | metadata | 🔢 |
| **286** | ayat in the longest surah (2, Al-Baqara) | metadata | 🔢 |
| **3** | ayat in the shortest surahs (103, 108, 110) | metadata | 🔢 |
| **30** | juz (reading parts) | metadata | 🔢 |
| **60** | hizb (half-juz) | metadata (via 240 quarters) | 🔢 |
| **240** | quarters of a hizb (*rubʿ al-ḥizb*) | metadata | 🔢 |
| **7** | manzil (reading stations) | metadata | 🔢 |
| **556** | rukuʿ (thematic sections) | metadata | 🔢 |
| **604** | pages of the standard Madina Mushaf | metadata | 🔢 |
| **15** | places of prostration (sajda) | metadata | 🔢 |
| **82,260** | pieces of text between spaces in the Tanzil verses | text | 🔢 |
| **77,429** | words, according to QAC | QAC file; also published in QAC's FAQ | ✅ `test_qac.py::test_word_count` |
| **128,219** | segments (word pieces) in QAC | QAC file (number of data rows) | ✅ `test_qac.py::test_segment_count` |
| **1,642** | distinct roots in QAC | QAC file (distinct `ROOT:` values) | ✅ `test_qac.py::test_distinct_roots_and_lemmas` |
| **4,832** | distinct lemmas in QAC | QAC file (distinct `LEM:` values) | ✅ `test_qac.py::test_distinct_roots_and_lemmas` |

> **Why 82,260 and 77,429 aren't the same "word count":** the difference is 4,831.
> Tanzil's text has small *pause marks* (ۚ ۖ ۗ …) and the sajda sign ۩, each separated by spaces,
> so splitting on spaces counts them as words. That accounts for **4,379** of the difference 🔢
> (the 15 ۩ signs match the 15 sajdas). The remaining **452** aren't explained yet. Finding out
> why is issue #9. Until then, QuranStats doesn't publish a single "number of words" as fact.

---

## 2. How the Quran is divided

There are two kinds of division, and it helps to keep them apart:

1. **Content divisions**: surah and ayah. These belong to the text itself.
2. **Reading divisions**: juz, hizb, manzil, rukuʿ, page. These are later conventions that help
   people read the Quran in portions (for example, all of it in a month). They split the text
   by *length* or by *page*, not by meaning, so a juz can start in the middle of a surah.

| Term | Plural | Count | What it is, in plain words |
|---|---|---|---|
| **Surah** (سورة) | suwar | 114 | A chapter. Each has a name (Al-Fatiha, Al-Baqara…) and a fixed number of ayat. |
| **Ayah** (آية) | ayat | 6,236 | A verse. Numbered from 1 inside each surah, so "2:255" means surah 2, ayah 255. |
| **Juz** (جزء) | ajzāʾ | 30 | The Quran split into 30 parts of roughly equal length. Reading one a day completes it in a month (common in Ramadan). |
| **Hizb** (حزب) | aḥzāb | 60 | Half a juz. |
| **Rubʿ al-ḥizb** (ربع الحزب) | | 240 | A quarter of a hizb (one-eighth of a juz). Marked with ۞ in many printed copies. |
| **Manzil** (منزل) | manāzil | 7 | The Quran split into 7 parts, for reading all of it in a week. |
| **Rukuʿ** (ركوع) | | 556 | A section, roughly a passage on one topic. Shown with an ع sign in the margin of many South Asian printed copies. The name means "bowing". Other editions count them differently; 556 is Tanzil's count. |
| **Page** (صفحة) | | 604 | A page of the standard Madina Mushaf print. "Page 1 starts at 1:1" lets us show the text the way it appears in that printed copy. |
| **Sajda** (سجدة) | | 15 | Verses where a reader traditionally prostrates. Tanzil labels each one *recommended* or *obligatory*. **These are Tanzil's labels, not ours.** Schools of Islamic law differ on this, and QuranStats takes no position. |
| **Meccan / Medinan** | | 86 / 28 | Whether a surah is classed as revealed before or after the Prophet's migration from Mecca to Medina (622 CE). This is Tanzil's classification; scholars differ on a few surahs. |
| **Revelation order** | | 1–114 | The traditional order in which surahs are thought to have been revealed. 96 (Al-ʿAlaq) is 1st. This is different from their order in the book. Sources differ; this is Tanzil's list. |

**Neutrality rule:** when a field is a scholarly classification (Meccan/Medinan, revelation order,
sajda type), the site always shows it as **"per Tanzil"**, never as plain fact.

---

## 3. File by file

### 3.1 `quran-uthmani.txt`: the text

One line per verse, with three fields separated by `|`:

```
2|255|ٱللَّهُ لَآ إِلَـٰهَ إِلَّا هُوَ ٱلْحَىُّ ٱلْقَيُّومُ ...
│  │   └── text: the verse, with all diacritics, exactly as published
│  └────── ayah number inside the surah (1..286 for surah 2)
└───────── surah number (1..114)
```

At the end there are 2 blank lines and a licence footer (lines starting with `#`). We skip those
when reading, and never delete them. Loaded by `load_text()` in `src/quranstats/tanzil.py`.

### 3.2 `quran-data.xml`: the metadata

An XML file. XML is text with tags like `<sura … />`; the facts live in **attributes**, the
`name="value"` pairs inside a tag. It has one section for each kind of division:

```xml
<suras>    <sura index="2" ayas="286" start="7" name="البقرة" tname="Al-Baqara"
                 ename="The Cow" type="Medinan" order="87" rukus="40" />      … 114 of these
<juzs>     <juz index="2" sura="2" aya="142" />                               …  30
<hizbs>    <quarter index="2" sura="2" aya="26" />                            … 240
<manzils>  <manzil index="2" sura="5" aya="1" />                              …   7
<rukus>    <ruku index="2" sura="2" aya="1" />                                … 556
<pages>    <page index="2" sura="2" aya="1" />                                … 604
<sajdas>   <sajda index="1" sura="7" aya="206" type="recommended" />          …  15
```

**`<sura>` attributes** (loaded by `load_surahs()`):

| Attribute | Meaning | Example (surah 2) |
|---|---|---|
| `index` | surah number | 2 |
| `ayas` | how many ayat it has | 286 |
| `start` | position of its first ayah if all 6,236 are numbered 0, 1, 2… in one long list. Al-Fatiha has 7 ayat (positions 0–6), so Al-Baqara starts at **7**. | 7 |
| `name` | Arabic name | البقرة |
| `tname` | name in Latin letters, for reading aloud | Al-Baqara |
| `ename` | English name | The Cow |
| `type` | Meccan or Medinan (per Tanzil) | Medinan |
| `order` | revelation order (per Tanzil) | 87 |
| `rukus` | how many rukuʿ sections it has | 40 |

**All the other tags work the same way: they're start markers.** `<juz index="2" sura="2" aya="142" />`
means "juz 2 **starts** at 2:142". A juz ends where the next one starts. The last one ends at 114:6.

**Hizbs:** Tanzil stores only the 240 *quarters*. A hizb is every 4 quarters, so hizb *n* starts
at quarter 4*n*−3 (hizb 1 = quarter 1, hizb 2 = quarter 5, and so on).

**Built-in cross-checks (future tests):** the `rukus` of all surahs add up to 556, which matches
the 556 `<ruku>` markers. The last surah's `start` + `ayas` = 6230 + 6 = 6,236.

### 3.3 `quranic-corpus-morphology-0.4.txt`: the grammar (QAC)

A tab-separated text file (QAC publishes it inside a zip; we store it extracted). After a 56-line licence header there are 128,219
rows, **one per segment** (word piece), with 4 columns:

```
LOCATION      FORM         TAG   FEATURES
(2:2:7:3)     mut~aqiyna   N     STEM|POS:N|ACT|PCPL|(VIII)|LEM:mut~aqiyn|ROOT:wqy|MP|GEN
```

| Column | Meaning | In the example |
|---|---|---|
| `LOCATION` | `(surah:ayah:word:segment)` | surah 2, ayah 2, **word 7, piece 3** |
| `FORM` | the piece as written, in Buckwalter (see CONCEPTS section 8) | مُتَّقِينَ |
| `TAG` | part of speech, in short | `N` = noun |
| `FEATURES` | everything else, separated by `\|` | see below |

**Reading `FEATURES`:** the first item says which kind of piece it is:
`PREFIX` (glued in front, 28,670), `STEM` (the core, 77,915) or `SUFFIX` (glued at the end, 21,634).
After that come key:value pairs and codes:

| Code | Meaning | Example |
|---|---|---|
| `POS:N` | part of speech (same as TAG) | noun |
| `LEM:…` | lemma, the dictionary entry (CONCEPTS section 4) | `mut~aqiyn`, "God-conscious one" |
| `ROOT:…` | root, the word family (CONCEPTS section 5) | `wqy`, the idea of guarding |
| `M` / `F` | masculine / feminine | |
| `S` / `D` / `P` | singular / dual (two) / plural, often combined: `MP` = masculine plural | `MP` |
| `NOM` / `ACC` / `GEN` | case: subject / object / after a preposition | `GEN` (after لِ "for") |
| `INDEF` | indefinite ("a book", not "the book") | |
| `1` / `2` / `3` + gender/number | person: `3MS` = he, `2MP` = you (plural), `1S` = I | |
| `PERF` / `IMPF` / `IMPV` | verb: completed ("wrote") / ongoing or future ("writes") / command ("write!") | |
| `PASS` | passive ("was written") | |
| `ACT PCPL` / `PASS PCPL` | active participle ("writer") / passive participle ("written") | `ACT PCPL` |
| `VN` | verbal noun ("the writing") | |
| `(II)`…`(XII)` | Arabic **verb form**: a standard pattern that changes a root's meaning. Form I is the basic one, so it isn't marked. | `(VIII)` |

**Most common TAGs** (45 in total; full list in the
[QAC tagset documentation](https://corpus.quran.com/documentation/tagset.jsp)):

| Tag | Meaning | Segments 🔢 |
|---|---|---|
| `N` | noun | 25,136 |
| `PRON` | pronoun (he, them, my…), usually a suffix | 24,685 |
| `V` | verb | 19,356 |
| `P` | preposition (in, for, from…) | 13,006 |
| `CONJ` | "and"-type conjunction | 9,450 |
| `DET` | the article *al-* ("the") | 8,377 |
| `PN` | proper noun (a name) | 3,911 |
| `REL` | relative pronoun (who, which) | 3,575 |
| `REM` | resumption particle (a "so / then" that starts a new clause) | 2,925 |
| `NEG` | negation (not, no) | 2,688 |
| `ACC` | particle that puts the next noun in the accusative (such as *inna*, "indeed") | 2,283 |
| `ADJ` | adjective | 1,961 |

---

## 4. Three counts that are easy to mix up

```
82,260  pieces between spaces in Tanzil   (includes pause marks)
   │    remove pause marks etc. (issue #9)
   ▼
77,429  words (QAC)                      ← what "number of words" should mean
   │    split each word into prefix / stem / suffix
   ▼
128,219 segments (QAC)                   ← what grammar statistics count
```

Whenever the site shows a count, it says which of these it is counting.
