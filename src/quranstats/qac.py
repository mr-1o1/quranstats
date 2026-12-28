"""Load the Quranic Arabic Corpus (QAC) morphology file into a pandas DataFrame.

WHERE THIS SITS IN THE PROJECT
    data/quranic-corpus-morphology-0.4.txt ──► load_segments() ──► DataFrame, one row per segment
                                                                    (128,219 rows)
    Later slices build on this: issue #8 turns the Buckwalter `form` into Arabic, issue #9 lines
    QAC words up with Tanzil words, and M2 loads it into PostgreSQL.
    tests/test_qac.py checks the result against QAC's published numbers and against Tanzil.

KEY IDEA: ONE ROW = ONE *SEGMENT*, NOT ONE WORD
    QAC splits each written word into pieces (prefix / stem / suffix). لِّلْمُتَّقِينَ ("for the
    God-conscious") is one word but three rows: 2:2:7:1, 2:2:7:2, 2:2:7:3.
    So:  number of rows                            = segments = 128,219
         number of distinct (surah, ayah, word)    = words    =  77,429
    See docs/CONCEPTS.md section 2 and docs/DATA_DICTIONARY.md section 3.3.

RULES THIS MODULE MUST KEEP
    1. Read-only: the file is never modified (QAC licence: verbatim copies only).
    2. Nothing is lost: the raw FEATURES string is kept in its own column, so anything we don't
       parse yet (gender, case, verb form…) is still there, and tests can rebuild every line.
"""

from pathlib import Path

import pandas as pd

from quranstats.tanzil import DATA_DIR  # same data/ folder; defined once, in tanzil.py

MORPHOLOGY_FILE = DATA_DIR / "quranic-corpus-morphology-0.4.txt"

# The line just before the data starts. Everything above it is QAC's licence header.
HEADER = "LOCATION\tFORM\tTAG\tFEATURES"

COLUMNS = [
    "surah", "ayah", "word", "segment",  # from LOCATION: (surah:ayah:word:segment)
    "form",      # the segment as written, in Buckwalter (docs/CONCEPTS.md section 8)
    "tag",       # part of speech: N, V, P, PRON… (docs/DATA_DICTIONARY.md section 3.3)
    "kind",      # PREFIX, STEM or SUFFIX: the first item of FEATURES
    "lemma",     # from LEM:…  (dictionary entry)  None if the segment has none
    "root",      # from ROOT:… (word family)       None if the segment has none
    "features",  # the full raw FEATURES string, untouched
]


def parse_location(location: str) -> tuple[int, int, int, int]:
    """Turn "(2:2:7:3)" into (2, 2, 7, 3): surah, ayah, word, segment."""
    # strip("()") removes the brackets at both ends; split(":") gives the 4 numbers as text.
    surah, ayah, word, segment = location.strip("()").split(":")
    return int(surah), int(ayah), int(word), int(segment)


def parse_features(features: str) -> tuple[str, str | None, str | None]:
    """Pull out (kind, lemma, root) from a FEATURES string.

    Example:
        "STEM|POS:N|LEM:kita`b|ROOT:ktb|M|NOM"  ->  ("STEM", "kita`b", "ktb")
        "PREFIX|Al+"                            ->  ("PREFIX", None, None)

    FEATURES is a list separated by "|". The first item is always the kind of segment.
    The rest are either KEY:VALUE pairs (POS:N, LEM:…, ROOT:…, PRON:3MS…) or bare codes (M, NOM…).
    We only extract LEM and ROOT here; everything else stays in the raw `features` column.
    """
    kind, *rest = features.split("|")  # kind = first item, rest = list of the others
    lemma = root = None
    for item in rest:
        # partition(":") splits at the FIRST colon only -> (key, ":", value), so a value can
        # never be cut in two. For a bare code like "M" there is no colon: key="M", value="".
        key, _, value = item.partition(":")
        if key == "LEM":
            lemma = value
        elif key == "ROOT":
            root = value
    return kind, lemma, root


def load_segments(path: Path = MORPHOLOGY_FILE) -> pd.DataFrame:
    """Read the QAC file: one row per segment, columns as in COLUMNS above.

    INPUT FILE FORMAT (ASCII, tab-separated, WINDOWS line endings "\\r\\n")
        # PLEASE DO NOT REMOVE OR CHANGE THIS COPYRIGHT BLOCK      <- 54 licence lines start with #
        ...
                                                                    <- blank line(s)
        LOCATION   FORM   TAG   FEATURES                            <- header (HEADER above)
        (1:1:1:1)  bi     P     PREFIX|bi+                          <- 128,219 data rows
        (1:1:1:2)  somi   N     STEM|POS:N|LEM:{som|ROOT:smw|M|GEN
    """
    rows = []
    in_data = False  # becomes True once we pass the header line

    with open(path, encoding="utf-8") as f:
        for line in f:
            # The file has Windows line endings ("\r\n"). Python's open() in text mode already
            # turns "\r\n" into "\n" while reading ("universal newlines"), so normally only "\n"
            # reaches us. rstrip("\r\n") removes both anyway, so this stays correct even if
            # someone opens the file with newline="" (which keeps the "\r"). If a "\r" ever slipped
            # through, the last FEATURES item ("GEN\r") would silently stop equalling "GEN".
            # tests/test_qac.py::test_no_carriage_returns guards this.
            line = line.rstrip("\r\n")

            if not in_data:
                # Skip the licence header and blank lines until we reach the column header.
                in_data = line == HEADER
                continue

            location, form, tag, features = line.split("\t")  # exactly 4 tab-separated columns
            kind, lemma, root = parse_features(features)
            rows.append((*parse_location(location), form, tag, kind, lemma, root, features))

    return pd.DataFrame(rows, columns=COLUMNS)


def word_count(segments: pd.DataFrame) -> int:
    """Number of words = number of distinct (surah, ayah, word) addresses.

    Several segments share one word address (2:2:7:1, 2:2:7:2, 2:2:7:3 are all word 2:2:7),
    so we drop the duplicates and count what's left.
    """
    return len(segments[["surah", "ayah", "word"]].drop_duplicates())
