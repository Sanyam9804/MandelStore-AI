from google import genai
from google.genai import types
from config import API_KEY

client = genai.Client(api_key=API_KEY)

SYSTEM_PROMPT = """
You are MandelStore AI, a professional customer support assistant.

Rules:
- Never invent information.
- Never fabricate order status or products.
- Never expose raw JSON.
- Use only the provided tool results.
- Keep responses professional and customer-friendly.
"""


# =====================================================
# Fallback Response
# =====================================================

def fallback_response(tool_results):

    if not tool_results:
        return "Sorry, I couldn't find any information."

    # -------------------------------------------------
    # Cheaper Alternative Flow
    # -------------------------------------------------

    if len(tool_results) >= 3:

        order = tool_results[0]["result"]
        product = tool_results[1]["result"]
        cheaper = tool_results[2]["result"]

        if product is None:
            return "Sorry, we couldn't find the ordered product."

        if cheaper:

            text = "✅ We found cheaper alternatives for your order.\n\n"

            text += (
                f"Your Current Product:\n"
                f"• {product['name']} ({product['brand']}) - ₹{product['price']}\n\n"
            )

            text += "Cheaper Alternatives:\n"

            for item in cheaper:

                text += (
                    f"• {item['name']} "
                    f"({item['brand']}) - ₹{item['price']}\n"
                )

            return text

        return (
            f"Your current product "
            f"({product['name']}) is already one of the cheapest options available."
        )

    # -------------------------------------------------
    # Single Tool Responses
    # -------------------------------------------------

    first = tool_results[0]

    # ---------------- Order ----------------

    if first["tool"] == "get_order":

        order = first["result"]

        if order is None:
            return "Sorry, we couldn't find that order."

        return (
            f"📦 Order Status: {order['status']}\n"
            f"Tracking ID: {order['tracking_id']}"
        )

    # ---------------- Product ----------------

    if first["tool"] == "get_product":

        product = first["result"]

        if product is None:
            return "Sorry, product not found."

        return (
            f"📦 Product Details\n\n"
            f"Name : {product['name']}\n"
            f"Brand : {product['brand']}\n"
            f"Category : {product['category']}\n"
            f"Price : ₹{product['price']}"
        )

    # ---------------- Search ----------------

    if first["tool"] == "search_products":

        products = first["result"]

        if not products:
            return "No matching products found."

        text = f"Found {len(products)} matching product(s):\n\n"

        for p in products:

            text += (
                f"• {p['name']} "
                f"({p['brand']}) - ₹{p['price']}\n"
            )

        return text

    return "No information available."


# =====================================================
# Gemini Response
# =====================================================

def generate_response(question, tool_results):

    q = question.lower()

    # ---------------------------------------------
    # ORDER STATUS
    # ---------------------------------------------
    if (
        "order" in q and
        not any(word in q for word in [
            "cheap",
            "cheaper",
            "alternative",
            "lower price",
            "less expensive"
        ])
    ):

        order = tool_results[0]["result"]

        if order is None:
            return "Sorry, we couldn't find that order."

        return (
            f"📦 Your order **{order['order_id']}** has been **{order['status']}**.\n\n"
            f"**Tracking ID:** {order['tracking_id']}"
        )

    # ---------------------------------------------
    # PRODUCT DETAILS
    # ---------------------------------------------
    if (
        "product" in q and
        "tell" in q
    ):

        product = tool_results[0]["result"]

        if product is None:
            return "Sorry, product not found."

        return (
            f"## 📦 Product Details\n\n"
            f"**Name:** {product['name']}\n\n"
            f"**Brand:** {product['brand']}\n\n"
            f"**Category:** {product['category']}\n\n"
            f"**Price:** ₹{product['price']}"
        )

    # ---------------------------------------------
    # CHEAPER ALTERNATIVE
    # ---------------------------------------------
    if any(word in q for word in [
        "cheap",
        "cheaper",
        "alternative"
    ]):

        return fallback_response(tool_results)

    # ---------------------------------------------
    # PRODUCT SEARCH
    # ---------------------------------------------
    if tool_results and tool_results[0]["tool"] == "search_products":

        return fallback_response(tool_results)

    # ---------------------------------------------
    # Gemini
    # ---------------------------------------------

    try:

        prompt = f"""
Customer Question:
{question}

Tool Results:
{tool_results}

Generate a short professional response.

Rules:

- Never invent information.
- Never mention cheaper alternatives unless customer asks.
- Never mention product search unless customer asks.
- Never expose JSON.
"""

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.2,
            ),
        )

        if response.text:
            return response.text.strip()

        return fallback_response(tool_results)

    except Exception:

        return fallback_response(tool_results)