from dataclasses import dataclass
from typing import Optional


@dataclass
class Product:
    sku: str
    name: str
    price: float
    stock: int
    currency: str = "USD"
    description: Optional[str] = None


@dataclass
class Order:
    order_id: str
    customer_email: str
    total_amount: float
    status: str
