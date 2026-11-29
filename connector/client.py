from abc import ABC, abstractmethod
from typing import List
from .models import Product, Order


class BaseCommerceAdapter(ABC):
    """Abstract base class that all e-commerce platform adapters must implement."""

    @abstractmethod
    def fetch_products(self) -> List[Product]:
        pass

    @abstractmethod
    def update_stock(self, sku: str, quantity: int) -> bool:
        pass

    @abstractmethod
    def fetch_orders(self) -> List[Order]:
        pass


class CommerceClient:
    """Unified client for interacting with e-commerce storefronts."""

    def __init__(self, adapter: BaseCommerceAdapter):
        self.adapter = adapter

    def list_products(self) -> List[Product]:
        return self.adapter.fetch_products()

    def sync_stock(self, sku: str, quantity: int) -> bool:
        if quantity < 0:
            raise ValueError("Stock quantity cannot be negative.")
        return self.adapter.update_stock(sku, quantity)

    def list_orders(self) -> List[Order]:
        return self.adapter.fetch_orders()
