import os

def env_bool(name: str, default: bool = False) -> bool:
    v = os.getenv(name)
    if v is None:
        return default
    return v.strip().lower() in ("1", "true", "yes", "y", "on")

USE_MOCK = env_bool("USE_MOCK", False)
ITEMS_TABLE_NAME = os.getenv("ITEMS_TABLE_NAME", "items")
DYNAMODB_ENDPOINT_URL = os.getenv("DYNAMODB_ENDPOINT_URL") or None
