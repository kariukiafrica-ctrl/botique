Semantic Search Service

This service builds and serves semantic search over the product catalog.

Components:
- `main.py` — FastAPI app exposing `/search` endpoint.
- `embeddings.py` — wrapper to compute text embeddings (pluggable: `sentence-transformers` if installed, otherwise a lightweight stub).
- `kafka_indexer.py` — Kafka consumer that listens to `product-updates` and indexes product docs (with embeddings) into Elasticsearch.

Run locally (dev):

```bash
cd services/search
pip install -r requirements.txt
# start app
uvicorn main:app --host 0.0.0.0 --port 8200
# in another terminal, run indexer
python kafka_indexer.py
```

Docker and k8s manifests are included.
