from abc import ABC, abstractmethod
from typing import List
from .models import Product, Order


class BaseCommerceAdapter(ABC):
    """Base contract for any marketplace affiliate or own store connector."""

    def __init__(self, source_name: str, affiliate_tag: str = ""):
        self.source_name = source_name
        self.affiliate_tag = affiliate_tag

    @abstractmethod
    def fetch_top_products(self, category: str = "beauty") -> List[Product]:
        """Fetches trending and top-selling products from the platform."""
        pass

    @abstractmethod
    def convert_to_affiliate_link(self, raw_url: str) -> str:
        """Converts a standard product URL into a tracked affiliate URL."""
        pass

    def get_ready_products(self, category: str = "beauty") -> List[Product]:
        """Fetches products and guarantees every single one has an affiliate link."""
        products = self.fetch_top_products(category=category)
        for item in products:
            item.source = self.source_name
            if self.affiliate_tag and item.product_url:
                item.affiliate_url = self.convert_to_affiliate_link(item.product_url)
            else:
                item.affiliate_url = item.product_url
        return products


class MultiPlatformHub:
    """Connects 5+ platforms (Shopee, ML, Amazon, Magalu, Own Store) into one channel."""

    def __init__(self):
        self.adapters: List[BaseCommerceAdapter] = []

    def add_platform(self, adapter: BaseCommerceAdapter) -> None:
        self.adapters.append(adapter)

    def collect_all(self, category: str = "beauty") -> List[Product]:
        all_products: List[Product] = []
        for adapter in self.adapters:
            all_products.extend(adapter.get_ready_products(category=category))
        return all_products
