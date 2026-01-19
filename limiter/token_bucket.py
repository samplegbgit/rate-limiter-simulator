import time
from .base import RateLimiter

class TokenBucket(RateLimiter):
    def __init__(self, capacity, refill_rate):
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.buckets = {}

    def allow_request(self, user_id, timestamp):
        bucket = self.buckets.get(user_id, {
            "tokens": self.capacity,
            "last": timestamp
        })

        elapsed = timestamp - bucket["last"]
        bucket["tokens"] = min(
            self.capacity,
            bucket["tokens"] + elapsed * self.refill_rate
        )

        bucket["last"] = timestamp

        if bucket["tokens"] >= 1:
            bucket["tokens"] -= 1
            self.buckets[user_id] = bucket
            return True

        self.buckets[user_id] = bucket
        return False
