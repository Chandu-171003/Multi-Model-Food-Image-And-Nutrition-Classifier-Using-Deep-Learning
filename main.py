import redis
from log_code import setup_logging
logger = setup_logging('main')

r = redis.Redis(host="localhost", port=6379)

logger.info(f'r.ping()')