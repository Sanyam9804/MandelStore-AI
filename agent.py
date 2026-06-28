"""
agent.py

Main AI Agent for MandelStore AI
"""

import re

from logger import logger
from tools import (
    get_order,
    get_product,
    search_products,
)
from response import generate_response


# ---------------------------------------------------
# Helper Functions
# ---------------------------------------------------

def extract_order_id(question: str):

    match = re.search(r"ORD-\d+", question.upper())

    return match.group() if match else None


def extract_product_id(question: str):

    match = re.search(r"P\d+", question.upper())

    return match.group() if match else None


# ---------------------------------------------------
# Main Agent
# ---------------------------------------------------

def run_agent(question: str) -> str:

    logger.info("=" * 60)
    logger.info(f"Question: {question}")

    tool_results = []

    q = question.lower()

    # =====================================================
    # ORDER RELATED QUESTIONS
    # =====================================================

    if "order" in q:

        order_id = extract_order_id(question)

        if not order_id:
            return "Please provide a valid Order ID (Example: ORD-1002)."

        order = get_order(order_id)

        tool_results.append({
            "tool": "get_order",
            "args": order_id,
            "result": order
        })

        if order is None:
            return generate_response(question, tool_results)

        # -------------------------------------------------
        # CHEAPER ALTERNATIVE
        # -------------------------------------------------

        if any(word in q for word in [
            "cheap",
            "cheaper",
            "alternative",
            "lower price",
            "less expensive"
        ]):

            product = get_product(order["product_id"])

            tool_results.append({
                "tool": "get_product",
                "args": order["product_id"],
                "result": product
            })

            if product:

                products = search_products(product["category"])

                cheaper_products = []

                for item in products:

                    if (
                        item["product_id"] != product["product_id"]
                        and item["price"] < product["price"]
                    ):
                        cheaper_products.append(item)

                tool_results.append({
                    "tool": "search_products",
                    "args": product["category"],
                    "result": cheaper_products
                })

            return generate_response(question, tool_results)

        # -------------------------------------------------
        # ORDER STATUS
        # -------------------------------------------------

        return generate_response(question, tool_results)

    # =====================================================
    # PRODUCT DETAILS
    # =====================================================

    product_id = extract_product_id(question)

    if product_id:

        product = get_product(product_id)

        tool_results.append({
            "tool": "get_product",
            "args": product_id,
            "result": product
        })

        return generate_response(question, tool_results)

    # =====================================================
    # PRODUCT SEARCH
    # =====================================================

    search_keywords = [

        "shoe",
        "shoes",
        "nike",
        "adidas",
        "puma",
        "reebok",

        "apple",
        "samsung",
        "google",

        "boat",
        "sony",
        "airpods",
        "buds",
        "headphone",
        "headphones",

        "laptop",
        "laptops",

        "phone",
        "phones",
        "smartphone",

        "watch",
        "watches",

        "book",
        "books",

        "electronics"

    ]

    if any(keyword in q for keyword in search_keywords):

        products = search_products(question)

        tool_results.append({

            "tool": "search_products",
            "args": question,
            "result": products

        })

        return generate_response(question, tool_results)

    # =====================================================
    # HELP
    # =====================================================

    return """
Sorry, I couldn't understand your request.

Try asking:

• Where is order ORD-1002?

• What is the status of order ORD-1002?

• Tell me about product P101

• Show Nike shoes

• Show laptops

• Show books

• Apple products

• Samsung phones

• Electronics under 5000

• Is there a cheaper alternative to order ORD-1002?
"""