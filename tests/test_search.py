import pytest

from shop.search import HelpPages


@pytest.fixture
def pages():
    pages = HelpPages("en")
    pages.add("account.md", "Change your email address or password in your account settings.")
    pages.add("billing.md", "Download an invoice with VAT from the billing page of your account.")
    pages.add("returns.md", "Send a sale item back within thirty days and we refund the card.")
    pages.add("shipping.md", "We ship to Canada and Mexico. Delivery takes five business days.")
    pages.add("warranty.md", "The warranty covers broken handles for two years.")
    return pages


def test_finds_the_page(pages):
    found = pages.search("sale item refund", limit=1)
    assert found[0]["source"] == "returns.md"
    found = pages.search("delivery to Canada", limit=1)
    assert found[0]["source"] == "shipping.md"
    found = pages.search("broken handles", limit=1)
    assert found[0]["source"] == "warranty.md"


def test_answers_something(pages):
    assert pages.search("VAT", limit=1)
