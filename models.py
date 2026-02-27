import redis
import os
import base64
from log_code import setup_logging
logger = setup_logging('models')


# Connect to Redis
r = redis.Redis(host="localhost", port=6379)

folder = "Models"

for file in os.listdir(folder):

    if file.endswith(".keras"):

        path = os.path.join(folder, file)

        # Open model in binary mode
        with open(path, "rb") as f:
            model_bytes = f.read()

        # Encode to base64 (safe for Redis storage)
        encoded_model = base64.b64encode(model_bytes)

        key_name = f"model:{file.replace('.keras','')}"

        r.set(key_name, encoded_model)

        logger.info(f"{key_name} stored in Redis")