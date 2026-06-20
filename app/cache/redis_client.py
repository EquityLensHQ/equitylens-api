"""
Cache expensive computations: 
    - metrics
    - score
    - thesis

Example keys: 
    metrics:AAPL
    score:AAPL
    thesis:AAPL
    stock:AAPL

TTL: 
    - stock data -> short (5-15 min)
    - metrics -> long (1-24 hours)
    - score -> long (1-24 hours)

"""

from redis import Redis 
import os 

import json

redis_client = Redis.from_url(
    os.getenv("REDIS_URL"),
    decode_responses=True
)

CACHE_TTL = 3600  # 1 hour

def get_cache(key: str): 
    value = redis_client.get(key)
    return json.loads(value) if value else None

def set_cache(key: str, data): 
    redis_client.setext(
        key,
        CACHE_TTL,
        json.dumps(data, default=str)
    )