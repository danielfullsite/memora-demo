"""Search over the help pages, before the model writes an answer."""
import re

from rank_bm25 import BM25Plus

STOP = {"the", "a", "an", "to", "of", "is", "are", "you", "your", "we", "it", "in", "for", "and", "or"}


def words(text):
    """Short words such as VAT stay, because customers search for them."""
    return [word for word in re.findall(r"[a-z]+", text.lower()) if word not in STOP]


def cosine_similarity(query, page):
    return sum(a * b for a, b in zip(query, page))


class HelpPages:
    """The pages of one shop."""

    def __init__(self, language="en"):
        self.language, self.names, self.texts = language, [], []

    def add(self, name, text):
        self.names.append(name)
        self.texts.append(text)

    def search(self, query, limit=3):
        ranker = BM25Plus([words(text) for text in self.texts])
        ranked = sorted(zip(ranker.get_scores(words(query)), self.names, self.texts), key=lambda hit: -hit[0])
        return [{"source": name, "text": text} for score, name, text in ranked[:limit]]

    async def search_async(self, query, limit=3):
        return self.search(query, limit)
