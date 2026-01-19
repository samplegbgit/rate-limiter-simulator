class RateLimiter:
    def allow_request(self, user_id, timestamp):
        raise NotImplementedError
