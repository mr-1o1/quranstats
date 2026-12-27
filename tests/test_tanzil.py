"""Verification checks for the Tanzil text and metadata (GitHub issue #6).

WHAT THESE TESTS ARE FOR
    They aren't only "does the code work" tests. Each one is a claim about the data that anyone
    can re-run with `uv run pytest -v`. Later they become the public verification page (M5).
    If a source file is replaced, corrupted or "cleaned" by mistake, one of these fails.

HOW PYTEST WORKS (short version)
    - pytest finds every function whose name starts with `test_` and runs it.
    - `assert <condition>` passes if the condition is True and fails the test if it's False.
    - A *fixture* (@pytest.fixture) is setup code shared by tests. A test asks for it by
      naming it as a parameter: `def test_x(text):` receives the result of `text()` below.
      scope="module" means the file is loaded once for this whole test file, not once per test.
"""

import pytest

from quranstats.tanzil import TEXT_FILE, load_surahs, load_text


@pytest.fixture(scope="module")
def text():
    """All 6,236 verses: columns surah, ayah, text."""
    return load_text()


@pytest.fixture(scope="module")
def surahs():
    """The 114 surah rows from the metadata XML."""
    return load_surahs()


# --- Counts ---------------------------------------------------------------------------------


def test_verse_count(text):
    # 6,236 is the standard verse count (Kufan counting, used by Tanzil and the Madina Mushaf).
    assert len(text) == 6236


def test_surah_count(text, surahs):
    # nunique() = number of distinct values. 114 distinct surah numbers in the text,
    # and 114 <sura> entries in the metadata.
    assert text["surah"].nunique() == 114
    assert len(surahs) == 114


def test_no_duplicate_verse(text):
    # duplicated() marks every row whose (surah, ayah) pair already appeared earlier.
    # .any() is True if at least one row is marked. We want none.
    assert not text.duplicated(["surah", "ayah"]).any()


def test_ayahs_are_numbered_1_to_n(text):
    # In every surah, ayah numbers must run 1, 2, 3 … n with no gap, repeat or wrong order.
    # groupby("surah") hands us one small table per surah.
    for surah, group in text.groupby("surah"):
        # The `, surah` part is the failure message: if this fails, pytest shows which surah.
        assert list(group["ayah"]) == list(range(1, len(group) + 1)), surah


# --- Cross-checks between the two files -----------------------------------------------------
# The text file and the metadata file are separate downloads. If they agree, an error in
# either one would have to be repeated exactly in the other to go unnoticed.


def test_metadata_total_is_6236(surahs):
    # Add up the `ayas` value of all 114 surahs.
    assert surahs["ayas"].sum() == 6236


def test_text_matches_metadata_per_surah(text, surahs):
    # counted:  how many verse lines each surah actually has in the text file.
    # expected: how many the metadata says it should have.
    # Both are pandas Series indexed by surah number, so `!=` compares surah 1 with
    # surah 1, surah 2 with surah 2, and so on.
    counted = text.groupby("surah").size()
    expected = surahs.set_index("surah")["ayas"]
    mismatches = counted[counted != expected]

    # If anything is off, the failure message lists exactly which surahs disagree.
    assert mismatches.empty, mismatches


# --- The text is untouched ------------------------------------------------------------------


def test_text_is_verbatim(text):
    # Proves load_text() changed nothing. Read the raw file a second, independent way,
    # keep only the verse lines, and compare them with lines rebuilt from the DataFrame.
    # One changed character anywhere in 6,236 verses fails this test.
    raw = [
        line.rstrip("\n")
        for line in TEXT_FILE.read_text(encoding="utf-8").splitlines(keepends=True)
        if line.strip() and not line.startswith("#")  # skip blank lines + license footer
    ]
    rebuilt = [f"{s}|{a}|{t}" for s, a, t in text.itertuples(index=False)]
    assert rebuilt == raw


def test_first_verse(text):
    # A human-readable spot check: the first verse is the basmala.
    #
    # Tanzil writes shadda (U+0651) BEFORE fatha (U+064E). Typing the marks in the
    # other order looks identical on screen but is a different string, so this
    # literal was copied from the file, not typed. See docs/CONCEPTS.md section 9.
    # Do NOT retype or reformat this literal: some editors and AI assistants silently
    # reorder the marks (this happened while writing this test). Paste it from the file.
    assert text.iloc[0]["text"] == "بِسْمِ ٱللَّهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ"
    assert "َّ" in text.iloc[0]["text"]  # shadda, then fatha
