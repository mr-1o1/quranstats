"""Load the Tanzil Quran text and surah metadata into pandas DataFrames.

WHERE THIS SITS IN THE PROJECT
    data/quran-uthmani.txt  ──► load_text()   ──► DataFrame, one row per verse  (6,236 rows)
    data/quran-data.xml     ──► load_surahs() ──► DataFrame, one row per surah  (114 rows)

    Everything later in the pipeline (QAC alignment, the database ingest, the API) starts from
    these two DataFrames. tests/test_tanzil.py checks them against published numbers.

RULES THIS MODULE MUST KEEP (from CLAUDE.md / docs/adr/001-data-sources.md)
    1. Read-only. The files in data/ are never written to.
    2. Verbatim. The verse text comes out byte-for-byte as Tanzil published it: no trimming,
       no Unicode normalization, no "cleaning". Tanzil's license requires this, and the
       numbers on the site must trace back to the untouched source.
       Searchable, simplified copies of the text are made elsewhere (issue #10), never here.

WHAT A "DataFrame" IS (for readers new to pandas)
    A table in memory: named columns, numbered rows. Like a spreadsheet you control with code.
    `df["surah"]` is one column; `len(df)` is the number of rows.
"""

from pathlib import Path
import xml.etree.ElementTree as ET  # Python's built-in XML reader; no extra install needed

import pandas as pd

# --- File locations -------------------------------------------------------------------------
# __file__ is this file: <repo>/src/quranstats/tanzil.py
# .parents[0] = src/quranstats, [1] = src, [2] = <repo>, so DATA_DIR = <repo>/data.
# Building the path from __file__ (not the current working directory) means the code finds
# the data no matter which folder you run it from.
DATA_DIR = Path(__file__).resolve().parents[2] / "data"
TEXT_FILE = DATA_DIR / "quran-uthmani.txt"
METADATA_FILE = DATA_DIR / "quran-data.xml"


def load_text(path: Path = TEXT_FILE) -> pd.DataFrame:
    """Read the Tanzil Uthmani text: one row per verse.

    INPUT FILE FORMAT (data/quran-uthmani.txt, UTF-8)
        1|1|بِسْمِ ٱللَّهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ        <- surah | ayah | verse text
        1|2|ٱلْحَمْدُ لِلَّهِ رَبِّ ٱلْعَـٰلَمِينَ
        ...                                           (6,236 verse lines)
                                                      <- 2 blank lines
        # PLEASE DO NOT REMOVE OR CHANGE THIS COPYRIGHT BLOCK   <- license footer, lines start with #

    RETURNS
        DataFrame with columns:
            surah (int)  1..114
            ayah  (int)  1..n within that surah
            text  (str)  the verse exactly as in the file

    Args:
        path: which file to read. Defaults to the repo's copy; tests could pass another file.
    """
    rows = []

    # encoding="utf-8": the file is UTF-8. Without this, Python may guess another encoding on
    # some systems and the Arabic would come out as mojibake (garbled, see docs/GLOSSARY.md).
    with open(path, encoding="utf-8") as f:
        for line in f:
            # Each line ends with "\n". Remove ONLY that. Plain .strip() would also remove spaces
            # or other whitespace at the edges, which would change the source text.
            line = line.rstrip("\n")

            # Skip the blank lines and the license footer. We skip them while reading;
            # the file itself is never changed.
            if not line or line.startswith("#"):
                continue

            # Split on "|" at most 2 times -> exactly 3 parts. If a "|" ever appeared inside a
            # verse, it would stay in `text` instead of producing a 4th column.
            surah, ayah, text = line.split("|", 2)

            # int(): the numbers are read as text ("2"), so convert them. Otherwise sorting
            # would put "10" before "2".
            rows.append((int(surah), int(ayah), text))

    return pd.DataFrame(rows, columns=["surah", "ayah", "text"])


def load_surahs(path: Path = METADATA_FILE) -> pd.DataFrame:
    """Read Tanzil's surah metadata: one row per surah.

    INPUT FILE FORMAT (data/quran-data.xml)
        XML, where all the facts live in *attributes* (name="value" pairs inside the tag):
        <sura index="1" ayas="7" start="0" name="الفاتحة" tname="Al-Faatiha"
              ename="The Opening" type="Meccan" order="5" rukus="1" />
        The file also has <juz>, <page>, <sajda> etc. We only read <sura> for now.

    RETURNS
        DataFrame with columns:
            surah (int)  index, 1..114
            ayas  (int)  how many ayat this surah has. Used to cross-check load_text().
            name  (str)  Arabic name
            tname (str)  transliterated name (Latin letters, for reading aloud)
            ename (str)  English name
            type  (str)  "Meccan" or "Medinan"
            order (int)  order of revelation (not the order in the mushaf)

    Args:
        path: which file to read. Defaults to the repo's copy.
    """
    root = ET.parse(path).getroot()

    # root.iter("sura") finds every <sura> tag anywhere in the file.
    # s.get("ayas") reads that attribute's value, always as a string, so numbers need int().
    rows = [
        {
            "surah": int(s.get("index")),
            "ayas": int(s.get("ayas")),
            "name": s.get("name"),
            "tname": s.get("tname"),
            "ename": s.get("ename"),
            "type": s.get("type"),
            "order": int(s.get("order")),
        }
        for s in root.iter("sura")
    ]
    return pd.DataFrame(rows)
