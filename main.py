from app.chat import AgentChat


def main():
    chatbot = AgentChat()

    print("Weather Chatbot Started!")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        try:
            response = chatbot.chat(user_input)
            print(f"Agent: {response}\n")

        except Exception as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
