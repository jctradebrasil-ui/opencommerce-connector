from typing import List
from ..client import BaseCommerceAdapter
from ..models import Product


class MagaluAdapter(BaseCommerceAdapter):
    """Connects to Parceiro Magalu and converts products into store links."""

    def __init__(self, store_slug: str):
        super().__init__(source_name="magalu", affiliate_tag=store_slug)

    def fetch_top_products(self, category: str = "beauty") -> List[Product]:
        """Fetches trending items for your Parceiro Magalu storefront."""
        return []

    def convert_to_affiliate_link(self, raw_url: str) -> str:
        """Converts Magalu product links to your Parceiro Magalu store URL."""
        if "magazineluiza.com.br" in raw_url:
            return raw_url.replace(
                "://magazineluiza.com.br",
                f"://magazinevoce.com.br/{self.affiliate_tag}"
            )
        return raw_url
