"""Search over the help pages, before the model writes an answer."""
import re
from pathlib import Path

import bm25s

PAGES = sorted((Path(__file__).resolve().parent.parent / "docs").glob("*.md"))


def words(text):
    return [word for word in re.findall(r"[a-z]+", text.lower()) if len(word) > 2]


INDEX = bm25s.BM25()
INDEX.index([words(path.read_text(encoding="utf8")) for path in PAGES], show_progress=False)


def search(question, limit=3):
    found, _ = INDEX.retrieve([words(question)], k=limit, show_progress=False)
    return [{"source": f"docs/{PAGES[at].name}"} for at in found[0]]
