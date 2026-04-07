import json
import uuid
from django.db import models, connection
from django.utils import timezone

# Create your models here.
class ConversationStorage(models.Model):
    id = models.AutoField(primary_key=True)
    conversation_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    conversation_json = models.JSONField()
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'lv_conversation_storage'

    def save_conversation_to_database(self, conversation_data):
        self.conversation_id = conversation_data['id']
        self.conversation_json = conversation_data
        self.created_at = timezone.now()
        self.updated_at = timezone.now()
        self.save()

    # Count conversations in the database
    def count_conversations(self):
        return ConversationStorage.objects.count()
    
    # Count have selected recommended items
    def count_selected_recommended(self):
        sql = """
    SELECT COUNT(*)
    FROM lv_conversation_storage
    WHERE jsonb_typeof(conversation_json->'selected_recommended_items') = 'array'
      AND jsonb_array_length(conversation_json->'selected_recommended_items') > 0;
    """
        count = 0
        with connection.cursor() as cur:
            cur.execute(sql)
            count = cur.fetchone()[0]
        return count