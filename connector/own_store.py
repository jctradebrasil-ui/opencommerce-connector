from typing import List
from ..client import BaseCommerceAdapter
from ..models import Product


class OwnStoreAdapter(BaseCommerceAdapter):
    """Allows you to add your own direct products into the unified catalog."""

    def __init__(self, custom_products: List[Product] = None):
        super().__init__(source_name="own_store", affiliate_tag="")
        self.custom_products = custom_products or []

    def fetch_top_products(self, category: str = "beauty") -> List[Product]:
        """Returns your own products so they are published alongside affiliate deals."""
        return self.custom_products

    def convert_to_affiliate_link(self, raw_url: str) -> str:
        """Own store products keep their direct checkout URL."""
        return raw_url
