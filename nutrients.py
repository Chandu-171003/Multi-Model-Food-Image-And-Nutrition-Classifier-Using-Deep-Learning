import redis
import json
from log_code import setup_logging
logger = setup_logging('nutrients')
# connect to redis
r = redis.Redis(host="localhost", port=6379, decode_responses=True)

# load food nutrients dat
with open("food_nutrition_data.json", "r") as f:
    data = json.load(f)

# store each food item in redis
for food, nutrients in data.items():
    key = f"food:{food}"
    r.set(key, json.dumps(nutrients))
    print(f"{key} stored in Redis")

logger.info(f"\nAll food nutrients uploaded successfully!")