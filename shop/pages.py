"""Reads the help pages of the shop, to search them."""
import trafilatura


def read(html: str) -> str:
    return trafilatura.extract(html, include_links=True, include_tables=True) or ""
