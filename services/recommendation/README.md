Recommendation microservice

This service provides personalized recommendations and processes user events.

Components:
- FastAPI app exposing `/recommend/{user_id}` endpoint.
- Kafka consumer that listens to `user-events` topic and updates Redis cached recommendations.
- Simple `Recommender` stub for plugging ML models.

Run locally (dev):

```bash
# from repo root
cd services/recommendation
pip install -r requirements.txt
# start service
uvicorn main:app --host 0.0.0.0 --port 8100
# start consumer
python kafka_consumer.py
```

Docker and k8s manifests included for containerized deployment.
