import os
import redis
import json
from django.conf import settings

_pool = None

def get_redis():
    global _pool
    if _pool is None:
        _pool = redis.ConnectionPool.from_url(
            getattr(settings, "REDIS_URL", os.getenv("REDIS_URL")),
            decode_responses=True,
        )
    return redis.Redis(connection_pool=_pool)

def check_uuid_valid(uuid: str) -> bool:
    """
    检查UUID是否存在
    """
    r = get_redis()
    return r.exists(f"conversation:{uuid}") == 1

def save_conversation(uuid: str, conversation_data: dict):
    """
    保存对话数据到Redis
    """
    r = get_redis()
    r.set(f"conversation:{uuid}", json.dumps(conversation_data))
    r.expire(f"conversation:{uuid}", 86400)  # 设置24小时过期
    

def load_conversation(uuid: str) -> dict:
    """
    加载对话数据从Redis
    """
    r = get_redis()
    data = r.get(f"conversation:{uuid}")
    return json.loads(data) if data else None

def delete_conversation(uuid: str):
    """
    删除对话数据从Redis
    """
    r = get_redis()
    r.delete(f"conversation:{uuid}")