from typing import List
from ..client import BaseCommerceAdapter
from ..models import Product


class AmazonAdapter(BaseCommerceAdapter):
    """Connects to Amazon Associates Brazil and converts top items."""

    def __init__(self, associate_tag: str):
        super().__init__(source_name="amazon", affiliate_tag=associate_tag)

    def fetch_top_products(self, category: str = "beauty") -> List[Product]:
        """Fetches best-selling products from Amazon Associates."""
        return []

    def convert_to_affiliate_link(self, raw_url: str) -> str:
        """Appends your Amazon Associates tracking tag to any Amazon URL."""
        separator = "&" if "?" in raw_url else "?"
        return f"{raw_url}{separator}tag={self.affiliate_tag}"
