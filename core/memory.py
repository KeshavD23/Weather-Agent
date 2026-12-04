class ConversationMemory:
    def __init__(self):
        self.memory = []

    def add_message(self,role, content):
        self.memory.append({ "role": role, "content": content })

    def get_history(self):
        return self.memory.copy()

    def clear(self):
        self.memory.clear()

if __name__ == "__main__":
    memory = ConversationMemory()

    memory.add_message("user", "Hello")
    memory.add_message("assistant", "Hi! How can I help?")

    print(memory.get_history())

    memory.clear()