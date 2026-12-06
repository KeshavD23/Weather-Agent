
import json

from core.memory import ConversationMemory
from core.prompt_manager import get_system_prompt
from services.groq_service import call_groq
from tools.weather_tool import execute_weather_tool


class AgentChat:

    def __init__(self):
        self.memory = ConversationMemory()
        self.max_tool_rounds = 5

    def chat(self, user_prompt: str) -> str:

        if not user_prompt.strip():
            raise ValueError("Message cannot be empty")

        system_prompt = {"role": "system","content": get_system_prompt()}
        user_message = {"role": "user","content": user_prompt}

        messages = [system_prompt,*self.memory.get_history(),user_message]

        # Store only messages generated in this turn
        turn_messages = []

        for _ in range(self.max_tool_rounds):

            # Ask the LLM
            assistant_message = call_groq(messages)

            messages.append(assistant_message)

            if not assistant_message.get("tool_calls"):

                content = assistant_message.get("content")

                if not isinstance(content, str) or not content.strip():
                    raise ValueError("Empty response from Groq")

                # Update memory after successful completion
                self.memory.add_message(user_message)

                for message in turn_messages:
                    self.memory.add_message(message)

                self.memory.add_message({"role": "assistant","content": content.strip()})

                return content.strip()

            # Execute requested tools
            turn_messages.append(assistant_message)

            for tool_call in assistant_message["tool_calls"]:

                tool_name = tool_call["function"]["name"]
                tool_call_id = tool_call["id"]

                try:
                    if tool_name != "get_weather":
                        raise ValueError("Unknown tool requested")

                    arguments = json.loads(
                        tool_call["function"]["arguments"]
                    )

                    if not isinstance(arguments, dict):
                        raise ValueError("Tool arguments must be an object")

                    tool_result = execute_weather_tool(arguments)

                except (ValueError, TypeError, KeyError) as error:
                    tool_result = json.dumps({
                        "error": str(error)
                    })

                except Exception:
                    tool_result = json.dumps({
                        "error": "Weather service is temporarily unavailable."
                    })

                tool_message = {
                    "role": "tool",
                    "tool_call_id": tool_call_id,
                    "content": tool_result
                }

                messages.append(tool_message)
                turn_messages.append(tool_message)

        raise RuntimeError("Maximum tool execution rounds reached")
