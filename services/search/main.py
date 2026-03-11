from fastapi import FastAPI, Query
from pydantic import BaseModel
from elasticsearch import Elasticsearch
import os
from embeddings import embed

ES_HOST = os.getenv('ELASTICSEARCH_HOST', 'http://elasticsearch:9200')
INDEX = os.getenv('SEARCH_INDEX', 'products')

app = FastAPI(title='Semantic Search')
es = Elasticsearch(ES_HOST)

class SearchResponse(BaseModel):
    id: str
    score: float
    source: dict

@app.get('/health')
def health():
    return {'status': 'ok'}

@app.get('/search')
def search(q: str = Query(..., min_length=1), k: int = 10):
    # compute embedding
    vec = embed(q)
    # Use Elasticsearch kNN/vector search if mapping supports `embedding` field
    # Fallback to text match if vector search not available
    try:
        body = {
            'size': k,
            'query': {
                'script_score': {
                    'query': {'match_all': {}},
                    'script': {
                        'source': "cosineSimilarity(params.query_vector, 'embedding') + 1.0",
                        'params': {'query_vector': vec}
                    }
                }
            }
        }
        res = es.search(index=INDEX, body=body)
        hits = res.get('hits', {}).get('hits', [])
        results = [{'id': h['_id'], 'score': h['_score'], 'source': h['_source']} for h in hits]
        return {'query': q, 'results': results}
    except Exception:
        # fallback simple match
        body = {
            'size': k,
            'query': {
                'multi_match': {
                    'query': q,
                    'fields': ['title^3', 'description', 'category']
                }
            }
        }
        res = es.search(index=INDEX, body=body)
        hits = res.get('hits', {}).get('hits', [])
        results = [{'id': h['_id'], 'score': h['_score'], 'source': h['_source']} for h in hits]
        return {'query': q, 'results': results}
