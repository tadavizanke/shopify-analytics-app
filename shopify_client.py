import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

SHOPIFY_STORE = os.getenv("SHOPIFY_STORE")
SHOPIFY_ACCESS_TOKEN = os.getenv("SHOPIFY_ACCESS_TOKEN")

def run_shopify_ql(query):
    """
    Executes a Shopify GraphQL query and returns JSON data.
    """
    url = f"https://{SHOPIFY_STORE}/admin/api/2025-10/graphql.json"
    headers = {
        "Content-Type": "application/json",
        "X-Shopify-Access-Token": SHOPIFY_ACCESS_TOKEN
    }
    response = requests.post(url, json={"query": query}, headers=headers)
    return response.json()
