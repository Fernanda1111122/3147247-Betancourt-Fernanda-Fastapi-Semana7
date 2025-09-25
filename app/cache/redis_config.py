from redis.asyncio import Redis

REDIS_URL = "redis://localhost:6379/0"
redis = Redis.from_url(REDIS_URL, encoding="utf-8", decode_responses=True)
