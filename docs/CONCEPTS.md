# Concepts, explained for anyone

QuranStats counts things in the Quran. To count anything you first have to agree on what
"a word" is, and in Arabic that's harder than it sounds. This page explains the ideas behind
our numbers, starting from zero. It assumes no Arabic and no linguistics.

For one-line definitions, see [`GLOSSARY.md`](GLOSSARY.md).

> All examples are real rows from our copy of the Quranic Arabic Corpus (QAC v0.4).
> Counts marked *(provisional)* came from a quick text search. They become official
> once the M1 parsing code reproduces them and they're added to the verification checks.

---

## 1. The text: surah, ayah, word

- **Surah**: a chapter. The Quran has **114**.
- **Ayah** (plural *ayat*): a verse. There are **6,236** in the counting we use (Tanzil, Kufan count).
- **Word**: anything written between two spaces. Simple in English. In Arabic it isn't (see §2).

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

- **77,429 words** (pieces of text between spaces)
- **128,219 segments** (the pieces those words split into)

Both numbers are correct; they count different things. The site always says which one it means.

## 3. Morphology: the study of a word's parts

**Morphology** means the *shape* (morph-) of words: which parts they are built from and
what each part adds. (Biologists use the same word for the shape of plants and animals.)

In this project, "morphology data" means the QAC file. For every segment it records:

- what kind of piece it is (prefix, stem, suffix)
- its **part of speech** (§6)
- its **lemma** (§4) and **root** (§5)
- grammar details such as gender, number and case (§7)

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

All of these share one lemma, **كِتَٰب (kitāb)**: 260 occurrences in total *(provisional)*.

**Why it matters:** if you search for one spelling you might find 11. If you search by lemma you
find 260. A tool that only matches spellings quietly gives you the wrong answer.

## 5. Root: the word family

Most Arabic words are built from a **root**: usually 3 consonants that carry a core meaning.
Patterns of vowels and extra letters are wrapped around the root to make related words.

The root **ك ت ب (k-t-b)** carries the idea of *writing*:

| Word | Meaning | Lemma occurrences *(provisional)* |
|---|---|---|
| كِتَٰب *kitāb* | book, scripture | 260 |
| كَتَبَ *kataba* | he wrote / prescribed | 49 |
| كَاتِب *kātib* | scribe | 6 |
| مَكْتُوب *maktūb* | written | 1 |

All the k-t-b words together: 319 segments *(provisional)*.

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
  This is why *kitābu / kitāba / kitābi* in §4 differ.

## 8. Writing Arabic in plain ASCII: Buckwalter

The QAC file doesn't use Arabic letters. It uses **Buckwalter transliteration**: one Latin
character for each Arabic character, chosen so that you can convert back with no loss.

`bisomi` → بِسْمِ (b = ب, i = kasra vowel, s = س, o = sukun "no vowel", m = م)

It looks strange but it's exact: an older or simpler program can't garble it, and it converts
back to the original Arabic letter for letter. Converting it is M1 slice 3.

## 9. Diacritics and normalization

Arabic letters are often written with small marks above or below them: short vowels and other
signs, called **diacritics** (*ḥarakāt*). Tanzil's Uthmani text includes all of them.

People searching usually type *without* those marks, and sometimes use a different form of the
same letter (أ إ آ ٱ are all variants of alef). **Normalization** means making a simplified copy
of the text, for example by removing diacritics and merging the alef variants, so that a search for
`كتاب` finds `ٱلْكِتَٰبُ`.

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
