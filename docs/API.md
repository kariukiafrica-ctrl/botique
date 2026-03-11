# API Endpoints (summary)

Catalog
- GET /api/catalog/products/ — list products
- POST /api/catalog/products/ — create product (seller)
- GET /api/catalog/products/{id}/ — retrieve product
- GET /api/catalog/variants/ — list variants
- POST /api/catalog/inventory/ — update inventory
- POST /api/catalog/reviews/ — add product review

Orders
- GET /api/orders/orders/ — list orders
- POST /api/orders/orders/ — create order
- POST /api/orders/orders/{id}/pay/ — initiate payment

Payments
- POST /api/payments/mpesa/ — initiate M-Pesa STK push (stub)

Recommendation & Search (services to be implemented)
- GET /api/recommendations/user/{user_id}/ — personalized recommendations
- GET /api/search/?q=... — semantic + keyword search

Auth
- /api/auth/token/ — JWT token endpoints (via SimpleJWT)

Notes:
- All write operations should be authenticated with JWT.
- Use role-based permissions for seller dashboards.
- Use idempotency keys for payment and order creation endpoints.
