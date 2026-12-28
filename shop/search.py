"""Search over the help pages with LanceDB's full-text index, before the model writes an answer."""
import re
import tempfile
from functools import cache
from pathlib import Path

import lancedb

DOCS = Path(__file__).resolve().parent.parent / "docs"


@cache
def pages():
    rows = []
    for path in sorted(DOCS.glob("*.md")):
        for part in re.split(r"(?m)^## ", path.read_text(encoding="utf8"))[1:]:
            title, _, text = part.partition("\n")
            rows.append({"source": f"{path.name}#{title.strip()}", "text": f"{title.strip()}\n{text.strip()}"})
    made = lancedb.connect(tempfile.mkdtemp()).create_table("pages", rows)
    made.create_fts_index("text")
    return made


def search(question, limit=5):
    return pages().search(question, query_type="fts").limit(limit).to_list()
