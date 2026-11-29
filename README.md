# opencommerce-connector

Unified Python library to simplify and standardize API integrations across e-commerce platforms and aggregator storefronts.

## Overview
`opencommerce-connector` solves product fragmentation in online retail by providing a standardized interface (`BaseCommerceAdapter`) and unified data models (`Product`, `Order`) to centralize products from multiple e-commerce channels into a single storefront.

## Features
- **Standardized Data Models:** Clean `Product` and `Order` dataclasses ready for multi-store normalization.
- **Modular Adapters:** Easily connect different e-commerce APIs using `BaseCommerceAdapter`.
- **Unified Catalog:** Aggregate inventory, orders, and pricing across multiple platforms in one channel.

## Quick Example

```python
from connector import BaseCommerceAdapter, Product, Order

class PartnerStoreAdapter(BaseCommerceAdapter):
    def fetch_products(self):
        return [
            Product(sku="PRD-001", name="Unified Item", price=99.90, stock=10)
        ]

    def update_stock(self, sku: str, quantity: int):
        return True

    def fetch_orders(self):
        return []
```

## License
Distributed under the MIT License. See `LICENSE` for more information.
