from rq import Queue
from redis import Redis
from app_config import settings

redis_conn = Redis.from_url(settings.REDIS_URL)
q = Queue('analysis', connection=redis_conn)
