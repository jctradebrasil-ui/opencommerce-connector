from dataclasses import dataclass
from typing import Optional


@dataclass
class Product:
    sku: str
    name: str
    price: float
    stock: int
    source: str = "own_store"
    category: str = "beauty"
    rating: float = 5.0
    sales_count: int = 0
    commission_rate: float = 0.0
    product_url: str = ""
    affiliate_url: str = ""
    image_url: str = ""
    currency: str = "BRL"
    description: Optional[str] = None


@dataclass
class Order:
    order_id: str
    customer_email: str
    total_amount: float
    status: str
