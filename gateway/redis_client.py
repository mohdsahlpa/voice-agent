import redis
import os
import sys

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
from shared.config import settings

class RedisClient:
    def __init__(self):
        self.client = redis.Redis(
            host=settings.REDIS_HOST, 
            port=settings.REDIS_PORT, 
            decode_responses=True
        )

    def set_status(self, job_id, status):
        self.client.set(f"job:{job_id}:status", status)

    def get_status(self, job_id):
        return self.client.get(f"job:{job_id}:status")

    def set_data(self, job_id, key, value):
        self.client.set(f"job:{job_id}:{key}", value)

    def get_data(self, job_id, key):
        return self.client.get(f"job:{job_id}:{key}")

redis_client = RedisClient()
