import json
from logger import logger

def load_orders():
    with open("data/orders.json", "r") as file:
        return json.load(file)


def load_products():
    with open("data/products.json", "r") as file:
        return json.load(file)


def get_order(order_id):
    logger.info(f"Calling get_order({order_id})")

    orders = load_orders()

    order = orders.get(order_id)

    if order:
        logger.info("Order Found")
    else:
        logger.warning("Order Not Found")

    return order


def get_product(product_id):
    logger.info(f"Calling get_product({product_id})")

    products = load_products()

    product = products.get(product_id)

    if product:
        logger.info("Product Found")
    else:
        logger.warning("Product Not Found")

    return product


import re

def search_products(query):

    products = load_products()

    query = query.lower()

    # Remove common words
    stop_words = [
        "show",
        "me",
        "find",
        "search",
        "for",
        "product",
        "products",
        "under",
        "the",
        "a",
        "an"
    ]

    words = []

    for word in query.split():

        if word not in stop_words:

            words.append(word)

    results = []

    for product in products.values():

        searchable = (
            product["name"] + " " +
            product["brand"] + " " +
            product["category"]
        ).lower()

        if all(word in searchable for word in words):

            results.append(product)

    return sorted(results, key=lambda x: x["price"])