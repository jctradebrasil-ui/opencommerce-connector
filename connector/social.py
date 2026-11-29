import urllib.request
import urllib.parse
import json
from .models import Product


class MetaSocialPublisher:
    """Publishes winning products automatically to Facebook Page and Instagram Business."""

    def __init__(self, access_token: str, fb_page_id: str = "", ig_user_id: str = ""):
        self.access_token = access_token
        self.fb_page_id = fb_page_id
        self.ig_user_id = ig_user_id
        self.graph_url = "https://facebook.com"

    def build_caption(self, product: Product, include_link: bool = True) -> str:
        """Creates a high-converting promotional caption for the product."""
        caption = (
            f"ACHADINHO MAIS VENDIDO ({product.source.upper()})\n\n"
            f"{product.name}\n"
            f"Avaliação: {product.rating} estrelas\n"
            f"Por apenas: R$ {product.price:.2f}\n\n"
        )
        if include_link:
            caption += f"Garanta o seu aqui: {product.affiliate_url}"
        else:
            caption += "Link direto na Bio e nos Stories!"
        return caption

    def post_to_facebook(self, product: Product) -> dict:
        """Posts product photo, price, and clickable affiliate link to Facebook Page."""
        if not self.fb_page_id or not product.image_url:
            return {"status": "skipped", "reason": "Missing Facebook Page ID or image"}

        url = f"{self.graph_url}/{self.fb_page_id}/photos"
        payload = urllib.parse.urlencode({
            "url": product.image_url,
            "caption": self.build_caption(product, include_link=True),
            "access_token": self.access_token,
        }).encode("utf-8")

        req = urllib.request.Request(url, data=payload, method="POST")
        with urllib.request.urlopen(req, timeout=15) as response:
            return json.loads(response.read().decode("utf-8"))

    def post_to_instagram(self, product: Product) -> dict:
        """Publishes product photo and promotional caption to Instagram Feed."""
        if not self.ig_user_id or not product.image_url:
            return {"status": "skipped", "reason": "Missing Instagram ID or image"}

        # Step 1: Create media container
        create_url = f"{self.graph_url}/{self.ig_user_id}/media"
        create_payload = urllib.parse.urlencode({
            "image_url": product.image_url,
            "caption": self.build_caption(product, include_link=False),
            "access_token": self.access_token,
        }).encode("utf-8")

        req1 = urllib.request.Request(create_url, data=create_payload, method="POST")
        with urllib.request.urlopen(req1, timeout=15) as res1:
            creation_id = json.loads(res1.read().decode("utf-8")).get("id")

        # Step 2: Publish container to Feed
        publish_url = f"{self.graph_url}/{self.ig_user_id}/media_publish"
        publish_payload = urllib.parse.urlencode({
            "creation_id": creation_id,
            "access_token": self.access_token,
        }).encode("utf-8")

        req2 = urllib.request.Request(publish_url, data=publish_payload, method="POST")
        with urllib.request.urlopen(req2, timeout=15) as res2:
            return json.loads(res2.read().decode("utf-8"))
