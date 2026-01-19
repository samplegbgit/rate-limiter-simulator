from limiter.token_bucket import TokenBucket
from limiter.sliding_window import SlidingWindow
from config import USERS, REQUEST_PATTERN

def run_simulation(limiter, name):
    print(f"\n--- {name} Simulation ---")

    for user in USERS:
        for t in REQUEST_PATTERN[user]:
            allowed = limiter.allow_request(user, t)
            status = "ALLOWED" if allowed else "DENIED"
            print(f"[{t:>4}s] {user:<5} → {status}")

if __name__ == "__main__":
    token_bucket = TokenBucket(capacity=3, refill_rate=1)
    sliding_window = SlidingWindow(limit=3, window_size=2)

    run_simulation(token_bucket, "Token Bucket")
    run_simulation(sliding_window, "Sliding Window")
