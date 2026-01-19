from collections import defaultdict, deque
from .base import RateLimiter

class SlidingWindow(RateLimiter):
    def __init__(self, limit, window_size):
        self.limit = limit
        self.window_size = window_size
        self.requests = defaultdict(deque)

    def allow_request(self, user_id, timestamp):
        window = self.requests[user_id]

        while window and window[0] <= timestamp - self.window_size:
            window.popleft()

        if len(window) < self.limit:
            window.append(timestamp)
            return True

        return False
