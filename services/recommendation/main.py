from fastapi import FastAPI, HTTPException
from recommender import Recommender
import redis
import os

REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379/0')

app = FastAPI(title='Recommendation Service')
recommender = Recommender()
redis_client = redis.from_url(REDIS_URL, decode_responses=True)

@app.get('/recommend/{user_id}')
def get_recommendations(user_id: str, k: int = 10):
    # Try cache first
    key = f'recs:{user_id}:{k}'
    cached = redis_client.get(key)
    if cached:
        return {'user_id': user_id, 'recommendations': [int(x) for x in cached.split(',')]}

    # Fallback to in-memory recommender
    recs = recommender.recommend(user_id, k=k)
    # Cache result
    if recs:
        redis_client.set(key, ','.join(str(x) for x in recs), ex=60*5)
    return {'user_id': user_id, 'recommendations': recs}

@app.post('/health')
def health():
    return {'status': 'ok'}
