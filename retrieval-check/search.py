"""How memora-checks asks your search a question. Yours to edit: init never writes it again."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from shop.search import HelpPages

K = 1  # how many results your tests look at to find each source

# Taken from your own test: test_finds_the_page, in tests/test_search.py:17
# It searches the documents of that test. Point it at your real ones when you want to check those.
pages = HelpPages('en')
pages.add('account.md', 'Change your email address or password in your account settings.')
pages.add('billing.md', 'Download an invoice with VAT from the billing page of your account.')
pages.add('returns.md', 'Send a sale item back within thirty days and we refund the card.')
pages.add('shipping.md', 'We ship to Canada and Mexico. Delivery takes five business days.')
pages.add('warranty.md', 'The warranty covers broken handles for two years.')
pages = pages


def search(question):
    """Return the source of each result, best first. Use names that survive a rebuild of the index."""
    found = pages.search(question, limit=10)
    return list(dict.fromkeys(" ".join(str(hit["source"]).split())[:80] for hit in found))
