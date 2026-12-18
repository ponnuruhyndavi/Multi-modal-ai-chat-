
class Conversation:

    def __init__(self, conversation_id):
        self.conversation_id = conversation_id
        self.messages = []

    def add_message(self, role, content):

        self.messages.append({
            "role": role,
            "content": content
        })

        # Keep only the latest five turns (10 messages).
        self.messages = self.messages[-10:]

    def get_history(self):
        return self.messages.copy()

    def clear(self):
        self.messages.clear()

    def get_turn_count(self):
        return len(self.messages) // 2
