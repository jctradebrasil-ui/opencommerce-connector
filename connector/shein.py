from typing import List
from ..client import BaseCommerceAdapter
from ..models import Product


class SheinAdapter(BaseCommerceAdapter):
    """Connects to Shein Affiliate program for beauty and fashion deals."""

    def __init__(self, affiliate_code: str):
        super().__init__(source_name="shein", affiliate_tag=affiliate_code)

    def fetch_top_products(self, category: str = "beauty") -> List[Product]:
        """Fetches top-rated beauty and lifestyle products from Shein."""
        return []

    def convert_to_affiliate_link(self, raw_url: str) -> str:
        """Appends your Shein affiliate referral parameter to the product link."""
        separator = "&" if "?" in raw_url else "?"
        return f"{raw_url}{separator}ref={self.affiliate_tag}"
