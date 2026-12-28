# Concepts, explained for anyone

QuranStats counts things in the Quran. To count anything you first have to agree on what
"a word" is, and in Arabic that's harder than it sounds. This page explains the ideas behind
our numbers, starting from zero. It assumes no Arabic and no linguistics.

For one-line definitions, see [`GLOSSARY.md`](GLOSSARY.md). For every number, field and code
in the data files (juz, page, `GEN`…), see [`DATA_DICTIONARY.md`](DATA_DICTIONARY.md).

> All examples are real rows from our copy of the Quranic Arabic Corpus (QAC v0.4).
> Counts marked *(provisional)* came from a quick text search and aren't checked by a test yet.
> Unmarked counts are checked in `tests/test_qac.py`.

---

## 0. Where our data comes from, and why there are three files

The text alone can't answer questions like "how often does the word *book* appear?" To answer
them we need three different things, and no single source provides all three:

| File | From | What's in it | What it lets us answer |
|---|---|---|---|
| `quran-uthmani.txt` | **Tanzil** | The Arabic text itself, one verse per line: `2\|2\|ذَٰلِكَ ٱلْكِتَٰبُ لَا رَيْبَ…` | "What does verse 2:2 say?" "How often does this exact spelling appear?" |
| `quranic-corpus-morphology-0.4.txt` | **QAC** | No readable text. A *description* of every word: its pieces, lemma, root, part of speech and grammar (in ASCII) | "How often does the *lemma* kitāb appear?" "All words from root k-t-b?" "How many verbs?" |
| `quran-data.xml` | **Tanzil** | Facts *about* each surah: name, number of ayat, Meccan/Medinan, juz and page divisions | "How many ayat in surah 2?" "Counts per Meccan vs Medinan surah?" |

Think of a library book. **Tanzil text** is the book itself. **QAC** is a linguist's notes on every
word in it. **Metadata** is the catalogue card.

**Why use two organisations instead of one?**
- **Tanzil** specialises in an accurate, verified *text*. It has no grammar data.
- **QAC** (University of Leeds) spent years annotating every word's grammar by hand. It doesn't
  publish the text in a form meant for display, only Buckwalter ASCII.
- They fit together because QAC's annotations were made on Tanzil's Uthmani text. Word 3 of 2:2 in
  one file is word 3 of 2:2 in the other. (There are a few exceptions, such as pause marks, which M1 slice 4 handles.)

**Why the sources also check each other.** Every check that passes builds trust in the numbers:
- the text has 6,236 lines, and the metadata's ayat counts also add up to 6,236;
- QAC's segments, converted back to Arabic, should spell out the same words Tanzil has.

If two independent files agree, a mistake in either one would show up. This is how we earn
"verifiable" (see `PRODUCT_BRIEF.md`). The exact versions, licences and checksums are in
`DATA_SOURCES.md`, and the reasons for each choice are in `adr/001-data-sources.md`.

## 1. The text: surah, ayah, word

- **Surah**: a chapter. The Quran has **114**.
- **Ayah** (plural *ayat*): a verse. There are **6,236** in the counting we use (Tanzil, Kufan count).
- **Word**: anything written between two spaces. Simple in English. In Arabic it isn't (see section 2).

Every word has an **address** like `2:2:3`, meaning surah 2, ayah 2, word 3.
That address is how every number on the site can be traced back to the exact spot in the text.

## 2. Why "word" is tricky in Arabic

In Arabic, small words like *the*, *and*, *for* and *his* are **glued onto** the word next to them.
Look at the 7th word of 2:2:

> **لِّلْمُتَّقِينَ** (*lil-muttaqīn*) = "**for the** God-conscious"

That's one written word but three pieces of meaning:

| Piece | Arabic | Meaning | Role |
|---|---|---|---|
| `l~i` | لِ | for | prefix |
| `lo` | الْ | the | prefix |
| `mut~aqiyna` | مُتَّقِينَ | God-conscious (people) | **stem** |

QAC calls each piece a **segment**. That's why our data has two different totals:

- **77,429 words** (QAC's count of written words; splitting the text on spaces gives more, because
  of pause marks: see `DATA_DICTIONARY.md` section 1)
- **128,219 segments** (the pieces those words split into)

Both numbers are correct; they count different things. The site always says which one it means.

## 3. Morphology: the study of a word's parts

**Morphology** means the *shape* (morph-) of words: which parts they are built from and
what each part adds. (Biologists use the same word for the shape of plants and animals.)

In this project, "morphology data" means the QAC file. For every segment it records:

- what kind of piece it is (prefix, stem, suffix)
- its **part of speech** (section 6)
- its **lemma** (section 4) and **root** (section 5)
- grammar details such as gender, number and case (section 7)

That's what lets us answer questions like "how often does this *word* appear?" instead of only
"how often does this exact *spelling* appear?"

## 4. Lemma: the dictionary entry

A word changes its spelling depending on how it's used in a sentence. English does this a little:
*run, runs, ran, running* are all the verb **run**. If you looked them up, you'd find one
dictionary entry: **run**. That entry is the **lemma**.

Arabic does this a lot. The noun *kitāb* ("book, scripture") appears in the Quran in different
spellings depending on its grammatical role in the sentence:

| Spelling in the text | How often *(provisional)* | Why it differs |
|---|---|---|
| كِتَٰبِ *kitābi* | 97 | after a preposition, or "the book **of**…" |
| كِتَٰبَ *kitāba* | 92 | as an object ("they recited **the book**") |
| كِتَٰبٌ *kitābun* | 18 | "**a** book", as a subject |
| كِتَٰبُ *kitābu* | 11 | "**the** book", as a subject |
| … | … | |

All of these share one lemma, **كِتَٰب (kitāb)**: 260 occurrences in total.

**Why it matters:** if you search for one spelling you might find 11. If you search by lemma you
find 260. A tool that only matches spellings quietly gives you the wrong answer.

## 5. Root: the word family

Most Arabic words are built from a **root**: usually 3 consonants that carry a core meaning.
Patterns of vowels and extra letters are wrapped around the root to make related words.

The root **ك ت ب (k-t-b)** carries the idea of *writing*:

| Word | Meaning | Lemma occurrences |
|---|---|---|
| كِتَٰب *kitāb* | book, scripture | 260 |
| كَتَبَ *kataba* | he wrote / prescribed | 49 |
| كَاتِب *kātib* | scribe | 6 |
| مَكْتُوب *maktūb* | written | 1 |

All the k-t-b words together: 319 segments. (kitāb, kataba and the 319 are checked by tests;
kātib and maktūb are still *(provisional)*.)

Another root you've already seen, from the first verse: **ر ح م (r-ḥ-m)**, *mercy* →
رَحْمَٰن *raḥmān* (the Most Merciful), رَحِيم *raḥīm* (the Especially Merciful), رَحْمَة *raḥmah* (mercy).

**How the three levels fit together**, from most specific to most general:

```
spelling (form)     كِتَٰبُ  كِتَٰبِ  كِتَٰبَ …      كَتَبَ  كُتِبَ  يَكْتُبُ …
        │                 \   |   /                 \    |    /
lemma (entry)            كِتَٰب (book)            كَتَبَ (to write)
        │                         \                  /
root (family)                       ك ت ب  (writing)
```

Not every word has a root. Short function words like فِي *fī* ("in") and particles have a lemma but no root.

## 6. Part of speech (POS)

The word's grammatical category, as in school grammar. QAC uses short tags:

| Tag | Meaning | Example from 1:1–2:2 |
|---|---|---|
| `N` | noun | حَمْد *ḥamd* (praise) |
| `PN` | proper noun (a name) | ٱللَّه *Allāh* |
| `ADJ` | adjective | رَحِيم *raḥīm* (merciful) |
| `V` | verb | كَتَبَ *kataba* (wrote) |
| `P` | preposition | فِي *fī* (in) |
| `DET` | determiner | الْ *al-* (the) |
| `PRON` | pronoun | ـهِ *-hi* (him/it) |
| `NEG` | negative particle | لَا *lā* (no) |
| `DEM` | demonstrative | ذَٰلِكَ *dhālika* (that) |

## 7. Grammar features (the small codes)

QAC rows end with codes like `M`, `MP`, `GEN`. They describe the word's grammar:

- **Gender**: `M` masculine, `F` feminine
- **Number**: `S` singular, `D` dual (exactly two; English has no dual), `P` plural. `MP` = masculine plural.
- **Case**: the role a noun plays, shown by its last vowel:
  `NOM` subject (*-u*), `ACC` object (*-a*), `GEN` after a preposition, or "of" (*-i*).
  This is why *kitābu / kitāba / kitābi* in section 4 differ.

## 8. Buckwalter: a secret code for writing Arabic with an English keyboard

**The short version:** Buckwalter is a **swap table**. Every Arabic letter and every vowel mark
gets exactly one English keyboard character. Swap them one by one and you get Arabic back, with
nothing lost. It's like a cipher, except it's public and the purpose isn't secrecy.

### Why would anyone do this?
In the 1990s many computers and programs could not show or store Arabic letters. Text came out
as garbage (see *mojibake* in the glossary). The linguist **Tim Buckwalter** solved this by
writing Arabic using only the basic keyboard characters that every computer could handle.
Researchers still use his system because it's plain, exact and easy to process with code. The QAC
file is written entirely in it. That's why its rows look like gibberish:

```
(1:1:2:1)   {ll~ahi   PN   …
```

### How to read it
Each character stands for **one** Arabic letter or mark. Some you'd guess, some you wouldn't:

| Buckwalter | Arabic | What it is | Guessable? |
|---|---|---|---|
| `b` `s` `m` `l` `k` `t` | ب س م ل ك ت | letters that sound like the English ones | yes |
| `h` / `H` | ه / ح | two *different* letters: lowercase and uppercase matter! | no |
| `E` | ع | the letter ʿayn | no |
| `*` | ذ | the letter dhal | no |
| `{` | ٱ | alef with a wasla mark (silent alef) | no |
| `a` `i` `u` | َ ِ ُ | the three short-vowel marks (fatha, kasra, damma) | sort of |
| `o` | ْ | sukun: "no vowel here" | no |
| `~` | ّ | shadda: "double this letter" | no |
| `` ` `` | ٰ | small "dagger" alef written above a letter | no |

### Worked example: the word *Allah* from 1:1
`{ll~ahi`, one character at a time:

```
{   l   l   ~   a   h   i
ٱ   ل   ل   ّ    َ   ه   ِ      →   ٱللَّهِ
```

Notice that `~` (shadda) comes **before** `a` (fatha). That's the same order Tanzil uses
(see the note on mark order in section 9). This is one reason QAC and Tanzil line up so well.

### What Buckwalter is *not*
It is **not a guide to pronunciation**. "bismillah" in a book is written so you can say it.
Buckwalter's `bisomi` is written so a **computer can convert it back exactly**: `o` isn't a
vowel you pronounce, it's the "no vowel" mark.

### Do you need to learn it?
No. In M1 slice 3 (issue #8) we write a converter, and from then on the site shows only
real Arabic. You only need to recognise it when you open the QAC file.

## 9. Diacritics and normalization

Arabic letters are often written with small marks above or below them: short vowels and other
signs, called **diacritics** (*ḥarakāt*). Tanzil's Uthmani text includes all of them.

People searching usually type *without* those marks, and sometimes use a different form of the
same letter (أ إ آ ٱ are all variants of alef). **Normalization** means making a simplified copy
of the text, for example by removing diacritics and merging the alef variants, so that a search for
`كتاب` finds `ٱلْكِتَٰبُ`.

**Watch out: the same letters can be two different strings.** When a letter has two marks,
such as shadda + fatha on the لّ in ٱللَّهِ, the computer stores them one after the other, and the
order can differ. Tanzil stores shadda first. If you type fatha first, it looks *identical* on
screen, but to a computer it's a different string, so an exact comparison fails. (Our first test
failed for exactly this reason.) Normalization has to put marks in a consistent order,
or remove them, before comparing.

**Rule:** we never change the Quran text itself. Normalization only creates a *separate*
search column next to the original. What you see on screen is always the verbatim source.

## 10. Other terms you'll meet

- **Token**: one counted item. Depending on context, a word or a segment. We always say which.
- **Corpus**: a collection of text prepared for analysis. "Quranic Arabic Corpus" = the Quran,
  annotated word by word.
- **Hapax legomenon** (plural *hapax legomena*): a word that occurs exactly once in the whole text. *maktūb* above is one (as a lemma).
- **Concordance / KWIC** (Key Word In Context): a list of every occurrence of a word, each shown with the words around it.
- **Provenance**: the record of where a number came from (which source file, and which query).
- **Checksum**: a fingerprint of a file. If even one byte changes, the fingerprint changes. Ours are in `DATA_SOURCES.md`.

---

*Sources: text from [Tanzil](https://tanzil.net) (CC BY 3.0); morphology from the
[Quranic Arabic Corpus](https://corpus.quran.com) (GNU GPL). English glosses are informal and only
explain the grammar; they are not translations.*
