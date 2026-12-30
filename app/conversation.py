class Conversation:

    def __init__(self, system_prompt):
        self.messages = [
            {
                "role": "system",
                "content": system_prompt
            }
        ]

    def add_message(self, role, content):
        self.messages.append({
            "role": role,
            "content": content
        })

        self.trim_history()

    def trim_history(self):
        system_message = self.messages[0]

        recent_messages = self.messages[1:][-10:]

        self.messages = [system_message] + recent_messages

    def get_history(self):
        return self.messages

    def clear_history(self):
        self.messages = [self.messages[0]]