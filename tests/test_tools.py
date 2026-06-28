"""
Unit Tests for tools.py
"""

from tools import (
    get_order,
    get_product,
    search_products
)


# -------------------------
# get_order()
# -------------------------

def test_valid_order():

    order = get_order("ORD-1002")

    assert order is not None
    assert order["order_id"] == "ORD-1002"


def test_invalid_order():

    order = get_order("ORD-9999")

    assert order is None


# -------------------------
# get_product()
# -------------------------

def test_valid_product():

    product = get_product("P101")

    assert product is not None
    assert product["product_id"] == "P101"


def test_invalid_product():

    product = get_product("P999")

    assert product is None


# -------------------------
# search_products()
# -------------------------

def test_search_shoes():

    results = search_products("Shoes")

    assert len(results) > 0


def test_search_nike():

    results = search_products("Nike")

    assert len(results) > 0


def test_search_laptops():

    results = search_products("Laptop")

    assert len(results) > 0


def test_search_books():

    results = search_products("Books")

    assert len(results) > 0


def test_empty_search():

    results = search_products("abcdefg")

    assert len(results) == 0