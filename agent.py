import random
from datetime import datetime, timedelta
from flask import Flask, request, jsonify

# ------------------ Intent Detection ------------------
def detect_intent(question):
    q = question.lower()
    intents = []
    if "sale" in q or "revenue" in q or "top selling" in q:
        intents.append("sales")
    if "inventory" in q or "stock" in q or "reorder" in q or "needed next month" in q or "go out of stock" in q:
        intents.append("inventory")
    if "customer" in q or "repeat orders" in q:
        intents.append("customers")
    return intents if intents else ["unknown"]

# ------------------ Mock ShopifyQL Runner ------------------
def run_shopify_ql(query):
    if "orders" in query:
        orders = []
        today = datetime.today()
        for i in range(30):  # last 30 days
            order_date = today - timedelta(days=i)
            orders.append({
                "date": order_date,
                "lineItems": [
                    {"title": "Demo Product A", "quantity": random.randint(1, 10)},
                    {"title": "Demo Product B", "quantity": random.randint(1, 5)}
                ],
                "customer": f"Customer {random.randint(1,5)}"
            })
        return {"orders": orders}

    if "products" in query:
        return [
            {"title": "Demo Product A", "inventoryQuantity": random.randint(5, 20)},
            {"title": "Demo Product B", "inventoryQuantity": random.randint(2, 15)}
        ]

# ------------------ Sales Explanation ------------------
def explain_sales(data, top_n=5, days=30):
    cutoff = datetime.today() - timedelta(days=days)
    sales_count = {}
    for order in data["orders"]:
        if order["date"] >= cutoff:
            for item in order["lineItems"]:
                title = item["title"]
                qty = item["quantity"]
                sales_count[title] = sales_count.get(title, 0) + qty
    if not sales_count:
        return "No sales data available."
    sorted_sales = sorted(sales_count.items(), key=lambda x: x[1], reverse=True)
    top_products = ", ".join([f"{title} ({qty} units)" for title, qty in sorted_sales[:top_n]])
    total_units = sum(sales_count.values())
    return f"Total units sold in last {days} days: {total_units}. Top {top_n} products: {top_products}"

# ------------------ Inventory Explanation ------------------
def explain_inventory(data, avg_daily_sales_dict=None, days=7):
    explanation_parts = []
    for item in data:
        title = item["title"]
        qty = item["inventoryQuantity"]
        part = f"{title}: {qty} units"
        if avg_daily_sales_dict and title in avg_daily_sales_dict:
            reorder = max(0, int(avg_daily_sales_dict[title]*days - qty))
            if reorder > 0:
                part += f" (Suggested reorder for next {days} days: {reorder} units)"
        explanation_parts.append(part)
    return "Inventory: " + ", ".join(explanation_parts)

# ------------------ Repeat Customers ------------------
def explain_customers(data, days=90):
    cutoff = datetime.today() - timedelta(days=days)
    customer_count = {}
    for order in data["orders"]:
        if order["date"] >= cutoff:
            cust = order["customer"]
            customer_count[cust] = customer_count.get(cust, 0) + 1
    repeat_customers = [cust for cust, count in customer_count.items() if count > 1]
    if not repeat_customers:
        return f"No repeat customers in last {days} days."
    return "Repeat customers in last 90 days: " + ", ".join(repeat_customers)

# ------------------ Main Question Processing ------------------
def process_question(question):
    detected_intents = detect_intent(question)
    answer_parts = []

    # Fixed sequence: Sales -> Inventory -> Customers
    intent_order = ["sales", "inventory", "customers"]

    avg_daily_sales_dict = {}
    raw_orders = run_shopify_ql("orders")
    inventory_data = run_shopify_ql("products")

    # Precompute avg daily sales
    sales_count = {}
    for order in raw_orders["orders"]:
        for item in order["lineItems"]:
            title = item["title"]
            qty = item["quantity"]
            sales_count[title] = sales_count.get(title, 0) + qty
    for title, total_qty in sales_count.items():
        avg_daily_sales_dict[title] = total_qty / 30

    # Process in fixed order
    for intent in intent_order:
        if intent not in detected_intents:
            continue
        if intent == "sales":
            explanation = explain_sales(raw_orders, top_n=5, days=30)
            answer_parts.append(explanation)
        if intent == "inventory":
            explanation = explain_inventory(inventory_data, avg_daily_sales_dict=avg_daily_sales_dict, days=7)
            answer_parts.append(explanation)
        if intent == "customers":
            explanation = explain_customers(raw_orders, days=90)
            answer_parts.append(explanation)

    if not answer_parts:
        return {"question": question, "answer": "I couldn’t understand the question. Please ask about sales, inventory, or customers.", "confidence": "low"}

    return {"question": question, "answer": " | ".join(answer_parts), "confidence": "medium"}