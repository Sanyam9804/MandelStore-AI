"""
Unit Tests for agent.py
"""

from agent import run_agent


def test_order_status():

    response = run_agent(
        "Where is order ORD-1002?"
    )

    assert response is not None


def test_product_lookup():

    response = run_agent(
        "Tell me about product P101"
    )

    assert response is not None


def test_product_search():

    response = run_agent(
        "Show me shoes"
    )

    assert response is not None


def test_cheaper_alternative():

    response = run_agent(
        "Is there a cheaper alternative to order ORD-1002?"
    )

    assert response is not None


def test_invalid_order():

    response = run_agent(
        "Where is order ORD-9999?"
    )

    assert response is not None


def test_unknown_question():

    response = run_agent(
        "How is the weather?"
    )

    assert response is not None