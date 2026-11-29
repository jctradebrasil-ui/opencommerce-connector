from typing import List
from ..client import BaseCommerceAdapter
from ..models import Product


class ShopeeAdapter(BaseCommerceAdapter):
    """Connects to Shopee Brazil Affiliate API and converts top products."""

    def __init__(self, affiliate_id: str, app_id: str = "", secret_key: str = ""):
        super().__init__(source_name="shopee", affiliate_tag=affiliate_id)
        self.app_id = app_id
        self.secret_key = secret_key

    def fetch_top_products(self, category: str = "beauty") -> List[Product]:
        """Fetches top-selling, high-commission items from Shopee Affiliate API."""
        # Ready to connect to Shopee GraphQL Affiliate endpoint once credentials arrive
        return []

    def convert_to_affiliate_link(self, raw_url: str) -> str:
        """Converts any Shopee product URL into your tracked affiliate link."""
        separator = "&" if "?" in raw_url else "?"
        return f"{raw_url}{separator}af_id={self.affiliate_tag}"
