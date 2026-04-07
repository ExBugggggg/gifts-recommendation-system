import json
import redis
from django.conf import settings
from django.utils import timezone
from chat.models import ConversationStorage

r = redis.Redis.from_url(settings.REDIS_URL, decode_responses=True)

def achieve_expired_cache():
    """
    定时任务：清理过期的对话缓存
    """
    current_time = timezone.now().timestamp()
    keys = r.keys("conversation:*")
    for key in keys:
        ttl = r.ttl(key)
        if ttl == -2:  # key不存在
            continue
        conversation_data = json.loads(r.get(key))
        # 将字符串时间转换成时间戳
        if conversation_data['last_activity_time'] < current_time - 600 or conversation_data['status'] == 'COMPLETED':
            # 判断是否进行了对话，如果进行了对话，则存储至数据库，否则直接删除
            if len(conversation_data['conversation_content']) <= 1:
                r.delete(key)
            else:
                # 假设有一个函数 save_conversation_to_db 用于保存对话到数据库
                ConversationStorage().save_conversation_to_database(conversation_data)
                r.delete(key)

