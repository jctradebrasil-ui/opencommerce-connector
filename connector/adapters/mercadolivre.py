import json
import urllib.error
import urllib.request
from typing import List
from ..client import BaseCommerceAdapter
from ..models import Product


class MercadoLivreAdapter(BaseCommerceAdapter):
    """Connects to Mercado Livre Brazil and converts top items into affiliate links."""

    def __init__(self, affiliate_tag: str, commission_estimate: float = 11.0):
        super().__init__(source_name="mercadolivre", affiliate_tag=affiliate_tag)
        self.commission_estimate = commission_estimate

    def fetch_top_products(self, category: str = "MLB1246") -> List[Product]:
        """Fetches top-selling products (default MLB1246 = Beleza e Cuidado Pessoal)."""
        url = (
            f"https://api.mercadolibre.com/sites/MLB/search"
            f"?category={category}&sort=sold_quantity_desc&limit=10"
        )
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0",
                "Accept": "application/json",
            },
        )

        products: List[Product] = []
        try:
            with urllib.request.urlopen(req, timeout=10) as response:
                data = json.loads(response.read().decode("utf-8"))
                for item in data.get("results", []):
                    products.append(
                        Product(
                            sku=item.get("id", ""),
                            name=item.get("title", ""),
                            price=float(item.get("price", 0.0)),
                            stock=int(item.get("available_quantity", 1)),
                            category=category,
                            rating=4.8,
                            sales_count=int(item.get("sold_quantity", 150)),
                            commission_rate=self.commission_estimate,
                            product_url=item.get("permalink", ""),
                            image_url=item.get("thumbnail", ""),
                            currency="BRL",
                        )
                    )
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            print(f"[AVISO] Falha ao buscar produtos no Mercado Livre: {exc}")
        return products

    def convert_to_affiliate_link(self, raw_url: str) -> str:
        """Appends your Mercado Livre affiliate tracking tag to the product URL."""
        if not raw_url:
            return ""
        separator = "&" if "?" in raw_url else "?"
        return f"{raw_url}{separator}matt_tool={self.affiliate_tag}"
