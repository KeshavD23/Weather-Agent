from core.memory import ConversationMemory
from core.prompt_manager import get_system_prompt
from services.groq_service import call_groq


class AgentChat:
    def __init__(self):
        self.memory = ConversationMemory()

    def chat(self, user_prompt: str) -> str:

        messages = [
            {
                "role": "system",
                "content": get_system_prompt()
            },
            *self.memory.get_history(),
            {
                "role": "user",
                "content": user_prompt
            }
        ]

        response = call_groq(messages)

        self.memory.add_message(role="user", content=user_prompt)
        self.memory.add_message(role="assistant", content=response)

        return response