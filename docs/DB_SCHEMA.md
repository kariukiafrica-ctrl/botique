# Database Schema Overview

Core tables and relationships (relational model):

- Seller
  - id, name, description
- Product
  - id, seller_id -> Seller, title, description, category
- ProductVariant
  - id, product_id -> Product, sku, price, attributes(JSON)
- Inventory
  - id, variant_id -> ProductVariant, quantity, reserved
- Listing
  - id, variant_id, seller_id, active, rank_score
- Review
  - id, product_id, user_id, rating, content, created_at

- Order
  - id, user_id, total_amount, status, created_at
- OrderItem
  - id, order_id -> Order, product_id, variant_id, seller_id, quantity, unit_price
- Shipment
  - id, order_id -> Order, provider, tracking_number, status
- PaymentRecord
  - id, order_id -> Order, provider, provider_reference, amount, status

Notes:
- Use UUIDs for public IDs in production (e.g., order numbers)
- Partitioning/sharding strategies: time-based partitions for order tables; read replicas for analytics
- Indexes: index `sku`, `seller_id`, `product.title`, `product.category`, `order.user_id`, `shipment.tracking_number`.

Vector stores and AI indices:
- Elasticsearch/OpenSearch for semantic vectors (embedding_id -> product_id mapping)
- Redis cache for precomputed recommendation lists per user
