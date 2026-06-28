from response import fallback_response


def test_order_not_found():

    result = fallback_response([
        {
            "tool": "get_order",
            "result": None
        }
    ])

    assert "couldn't find" in result.lower()


def test_product_not_found():

    result = fallback_response([
        {
            "tool": "get_product",
            "result": None
        }
    ])

    assert "product" in result.lower()


def test_empty_search():

    result = fallback_response([
        {
            "tool": "search_products",
            "result": []
        }
    ])

    assert "no matching" in result.lower()