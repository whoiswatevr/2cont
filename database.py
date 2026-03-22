from typing import List, Optional

sample_products = [
    {"product_id": 123, "name": "Smartphone", "category": "Electronics", "price": 599.99},
    {"product_id": 456, "name": "Phone Case", "category": "Accessories", "price": 19.99},
    {"product_id": 789, "name": "Iphone", "category": "Electronics", "price": 1299.99},
    {"product_id": 101, "name": "Headphones", "category": "Accessories", "price": 99.99},
    {"product_id": 202, "name": "Smartwatch", "category": "Electronics", "price": 299.99},
]

def find_products(keyword: str, category: Optional[str] = None, limit: int = 10):
    res = [p for p in sample_products if keyword.lower() in p["name"].lower()]
    if category:
        res = [p for p in res if p["category"].lower() == category.lower()]
    return res[:limit]