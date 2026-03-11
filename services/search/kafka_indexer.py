import os
import json
from kafka import KafkaConsumer
from embeddings import embed
from elasticsearch import Elasticsearch

KAFKA = os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092')
TOPIC = os.getenv('KAFKA_PRODUCT_TOPIC', 'product-updates')
ES_HOST = os.getenv('ELASTICSEARCH_HOST', 'http://localhost:9200')
INDEX = os.getenv('SEARCH_INDEX', 'products')

es = Elasticsearch(ES_HOST)
consumer = KafkaConsumer(
    TOPIC,
    bootstrap_servers=[KAFKA],
    value_deserializer=lambda m: json.loads(m.decode('utf-8')),
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id='search-indexer'
)

print('Starting search indexer...')
for msg in consumer:
    try:
        doc = msg.value
        # Expected doc: {id, title, description, category, ...}
        doc_id = str(doc.get('id') or doc.get('product_id'))
        text = (doc.get('title','') + '\n' + doc.get('description','')).strip()
        vec = embed(text)
        body = doc.copy()
        body['embedding'] = vec
        es.index(index=INDEX, id=doc_id, body=body)
        print(f'Indexed product {doc_id}')
    except Exception as e:
        print('Indexer error', e)
