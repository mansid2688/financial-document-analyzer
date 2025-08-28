from rq import Worker, Queue, Connection
from redis import Redis
from app_config import settings

listen = ['analysis']

def main():
    conn = Redis.from_url(settings.REDIS_URL)
    with Connection(conn):
        worker = Worker(map(Queue, listen))
        worker.work()

if __name__ == '__main__':
    main()
