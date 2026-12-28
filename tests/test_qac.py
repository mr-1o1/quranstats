"""Verification checks for the QAC morphology file (GitHub issue #7).

Like tests/test_tanzil.py, each test is a claim about the data that anyone can re-run with
`uv run pytest -v`. They check three things:
    1. QAC's own published numbers (128,219 segments, 77,429 words);
    2. that QAC and Tanzil agree on which verses exist (two independent sources);
    3. that parsing lost and changed nothing.
Numbers quoted in docs/CONCEPTS.md and docs/DATA_DICTIONARY.md are pinned here, so the docs
can't silently drift from the data.
"""

import pytest

from quranstats.qac import MORPHOLOGY_FILE, HEADER, load_segments, word_count
from quranstats.tanzil import load_text


@pytest.fixture(scope="module")
def seg():
    """All 128,219 QAC segments (loaded once for this whole file, about 1 second)."""
    return load_segments()


# --- QAC's published totals -----------------------------------------------------------------


def test_segment_count(seg):
    # One row per segment (word piece). 128,219 = rows in the file after the header.
    assert len(seg) == 128_219


def test_word_count(seg):
    # 77,429 words, the number QAC publishes in its FAQ. A word = a distinct (surah, ayah, word)
    # address; its segments share that address (see word_count() in qac.py).
    assert word_count(seg) == 77_429


def test_segment_kinds(seg):
    # Every segment is exactly one of three kinds. If a new kind appeared, our parsing
    # assumptions would be wrong, so we want to know.
    assert seg["kind"].value_counts().to_dict() == {
        "STEM": 77_915,
        "PREFIX": 28_670,
        "SUFFIX": 21_634,
    }


# --- QAC agrees with Tanzil -----------------------------------------------------------------


def test_same_verses_as_tanzil(seg):
    # QAC was built on the Tanzil Uthmani text. Both must contain exactly the same 6,236
    # (surah, ayah) pairs: no verse missing from QAC, no verse QAC invented.
    qac_verses = set(seg[["surah", "ayah"]].itertuples(index=False, name=None))
    tanzil_verses = set(load_text()[["surah", "ayah"]].itertuples(index=False, name=None))
    assert qac_verses == tanzil_verses
    assert len(qac_verses) == 6236


# --- The numbering has no gaps --------------------------------------------------------------


def test_segments_numbered_1_to_n(seg):
    # Inside each word, segments must be 1, 2, 3… in file order.
    # cumcount() numbers the rows of each group 0, 1, 2… so +1 should equal `segment`.
    expected = seg.groupby(["surah", "ayah", "word"]).cumcount() + 1
    assert (seg["segment"] == expected).all()


def test_words_numbered_1_to_n(seg):
    # Inside each verse, words must be 1, 2, 3… with no gap. Same trick, one row per word.
    words = seg[["surah", "ayah", "word"]].drop_duplicates()
    expected = words.groupby(["surah", "ayah"]).cumcount() + 1
    assert (words["word"] == expected).all()


def test_every_word_has_a_stem(seg):
    # A prefix or suffix can't stand alone: every word has at least one STEM.
    # (486 words have two stems, e.g. مِمَّا "from what" = min + maA.)
    stems_per_word = (seg["kind"] == "STEM").groupby([seg["surah"], seg["ayah"], seg["word"]]).sum()
    assert stems_per_word.min() == 1
    assert (stems_per_word == 2).sum() == 486


# --- Parsing is lossless and consistent ------------------------------------------------------


def test_rebuilds_file_exactly(seg):
    # Rebuild every data line from the DataFrame and compare with the raw file.
    # Proves no row was dropped, reordered, or changed (including stray "\r" characters).
    raw = MORPHOLOGY_FILE.read_text(encoding="utf-8").splitlines()  # splitlines handles \r\n
    raw_data = raw[raw.index(HEADER) + 1 :]  # everything after the header line
    rebuilt = [
        f"({r.surah}:{r.ayah}:{r.word}:{r.segment})\t{r.form}\t{r.tag}\t{r.features}"
        for r in seg.itertuples(index=False)
    ]
    assert rebuilt == raw_data


def test_tag_matches_pos_feature(seg):
    # Stems repeat their part of speech inside FEATURES ("POS:N"). It must equal the TAG
    # column; otherwise we wouldn't know which one to trust.
    stems = seg[seg["kind"] == "STEM"]
    pos = stems["features"].str.extract(r"POS:([^|]+)")[0]  # text after "POS:" up to the next |
    assert pos.notna().all()  # every stem has a POS
    assert (pos == stems["tag"]).all()


def test_only_stems_have_lemma_and_root(seg):
    # Prefixes (wa-, al-, bi-…) and suffixes (-hu, -hum…) never carry a lemma or root.
    not_stem = seg[seg["kind"] != "STEM"]
    assert not_stem["lemma"].isna().all()
    assert not_stem["root"].isna().all()


def test_no_carriage_returns(seg):
    # The file has Windows line endings (\r\n). Python normally converts them while reading,
    # but if a "\r" ever survived (e.g. a change to how the file is opened), the last FEATURES
    # item ("GEN\r") would silently stop matching. This catches that.
    assert not seg["features"].str.contains("\r").any()


# --- Numbers quoted in the docs -------------------------------------------------------------


def test_distinct_roots_and_lemmas(seg):
    # docs/DATA_DICTIONARY.md section 1. Counted as distinct QAC spellings (Buckwalter).
    assert seg["root"].nunique() == 1642
    assert seg["lemma"].nunique() == 4832


def test_kitab_examples(seg):
    # docs/CONCEPTS.md sections 4 and 5: lemma كِتَٰب (kita`b) and root ك ت ب (ktb).
    # Counted in segments; each of these is a stem, so it's also the number of words.
    assert (seg["lemma"] == "kita`b").sum() == 260
    assert (seg["lemma"] == "kataba").sum() == 49
    assert (seg["root"] == "ktb").sum() == 319
