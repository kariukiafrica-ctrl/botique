import json
import os
import time
from kafka import KafkaConsumer
import redis
from recommender import Recommender

KAFKA_SERVERS = os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092')
TOPIC = os.getenv('KAFKA_USER_EVENTS_TOPIC', 'user-events')
REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379/0')

consumer = KafkaConsumer(
    TOPIC,
    bootstrap_servers=[KAFKA_SERVERS],
    value_deserializer=lambda m: json.loads(m.decode('utf-8')),
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id='recommendation-service'
)

redis_client = redis.from_url(REDIS_URL, decode_responses=True)
recommender = Recommender()

print(f"Listening for events on {TOPIC} -> {KAFKA_SERVERS}")
for msg in consumer:
    try:
        event = msg.value
        user_id = event.get('user_id')
        if not user_id:
            continue
        # update model
        recommender.update_user_event(user_id, event)
        # compute quick recommendations
        recs = recommender.recommend(user_id, k=20)
        # persist cache in redis
        key = f'recs:{user_id}:20'
        if recs:
            redis_client.set(key, ','.join(str(x) for x in recs), ex=60*60)
        print(f"Updated recommendations for {user_id}: {recs[:5]}")
    except Exception as e:
        print('Error processing message', e)
        time.sleep(1)
