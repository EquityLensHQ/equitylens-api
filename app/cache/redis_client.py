"""


"""

from redis import Redis 
import os 

import json

redis_client = Redis(
    host=os.getenv("REDIS_HOST"),
    port=6379,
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