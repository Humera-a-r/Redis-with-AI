from redis_client import redis_client

class WorkingMemory:
    def __init__(self, session_id):
        self.session_id=f"session:{session_id}"
        
    def add_message(self, role, message):
        formatted_message=f"{role}:{message}"

        redis_client.rpush(
            self.session_id,
            formatted_message
        )
        
        
        redis_client.expire(
            self.session_id,
            300
        )
        redis_client.ltrim(
            self.session_id,
            -10,
            -1
        )
    def get_messages(self):
        return redis_client.lrange(
            self.session_id,
            0,
            -1
        )