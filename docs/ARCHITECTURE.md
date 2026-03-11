# Architecture Overview

High-level microservice-inspired modular architecture:

- `backend/` - Django monorepo exposing REST APIs via DRF. Contains modular apps: `accounts`, `catalog`, `orders`, `payments`, `recommendations`, `search`, `analytics`, `fraud`, `logistics`.
- `services/` - (future) independent microservices can be split into separate repositories; Kafka and Celery are used for async messaging and background work.
- `frontend/` - Next.js app for web, `mobile/` - React Native app for iOS/Android.
- Data stores:
  - PostgreSQL for relational transactional data
  - Redis for caching and Celery broker
  - Kafka for event streaming between services
  - Elasticsearch/OpenSearch for semantic search index

Scaling strategies:
- Stateless API pods behind NGINX + Cloudflare CDN
- Separate read replicas for PostgreSQL
- Horizontal autoscaling of worker pods and recommendation/search services
- Use Kafka topics for high-throughput events: orders, inventory, analytics

AI components:
- Recommendation service subscribes to user events topic, updates user embeddings and model outputs; serves recommendations via low-latency cache (Redis).
- Semantic search uses vector store (Elasticsearch or OpenSearch) with embeddings produced by a model/service.

Payments:
- M-Pesa integration implemented in `payments` app via dedicated gateway module and background reconciliation jobs.

Security & Observability:
- JWT authentication, rate limiting, WAF rules on NGINX + Cloudflare
- Centralized logging and metrics (Prometheus + Grafana), distributed tracing (Jaeger)

Deployment:
- Containerized with Docker, deployed on Kubernetes with manifests in `k8s/`.
