
class ConversationMemory:
    def __init__(self):
        self.memory = []

    def add_message(self, message: dict):
        """Store a complete conversation message."""
        self.memory.append(message)

    def get_history(self):
        """Return conversation history."""
        return self.memory.copy()

    def clear(self):
        """Clear conversation history."""
        self.memory.clear()


if __name__ == "__main__":
    memory = ConversationMemory()

    memory.add_message({"role": "user", "content": "Hello"}})
    memory.add_message({"role": "assistant","content": "Hi! How can I help?"})

    print(memory.get_history())

    memory.clear()    