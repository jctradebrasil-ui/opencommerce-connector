from typing import List
from .models import Product


class ProfitCurator:
    """Filters only high-converting, high-commission, top-rated products."""

    def __init__(
        self,
        min_rating: float = 4.7,
        min_sales: int = 100,
        min_commission: float = 8.0,
        min_price: float = 35.0,
    ):
        self.min_rating = min_rating
        self.min_sales = min_sales
        self.min_commission = min_commission
        self.min_price = min_price

    def filter_winners(self, products: List[Product]) -> List[Product]:
        winners = []
        for p in products:
            # Own store products skip affiliate commission check
            if p.source == "own_store" and p.stock > 0:
                winners.append(p)
                continue

            # Affiliate products must pass all profitability & quality rules
            if (
                p.stock > 0
                and p.rating >= self.min_rating
                and p.sales_count >= self.min_sales
                and p.commission_rate >= self.min_commission
                and p.price >= self.min_price
                and p.affiliate_url != ""
            ):
                winners.append(p)

        # Sort by highest commission and sales volume first
        winners.sort(key=lambda x: (x.commission_rate, x.sales_count), reverse=True)
        return winners
