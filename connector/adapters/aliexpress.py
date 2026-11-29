from typing import List
from ..client import BaseCommerceAdapter
from ..models import Product


class AliExpressAdapter(BaseCommerceAdapter):
    """Connects to AliExpress Portals and converts viral items."""

    def __init__(self, tracking_id: str):
        super().__init__(source_name="aliexpress", affiliate_tag=tracking_id)

    def fetch_top_products(self, category: str = "beauty") -> List[Product]:
        """Fetches high-converting viral items from AliExpress."""
        return []

    def convert_to_affiliate_link(self, raw_url: str) -> str:
        """Appends your AliExpress affiliate tracking ID to the URL."""
        separator = "&" if "?" in raw_url else "?"
        return f"{raw_url}{separator}aff_fcid={self.affiliate_tag}"
