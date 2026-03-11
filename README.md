# Marketplace Monorepo

Production-grade multi-vendor e-commerce platform scaffold.

Tech stack:
- Backend: Django, Django REST Framework, PostgreSQL, Redis, Celery, Kafka
- Frontend: Next.js (React), React Native mobile app
- Infrastructure: Docker, Kubernetes, NGINX, Cloudflare CDN

This repository contains a modular, microservice-inspired architecture suitable for scaling to millions of users.

Quick start (development):

1. Install Docker & Docker Compose
2. Run:

```bash
cd botique
docker-compose up --build
```

3. Backend API will be available at `http://localhost:8000/api/`

See `docs/ARCHITECTURE.md` for architecture and deployment instructions.
