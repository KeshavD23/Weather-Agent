from app.chat import ChatApplication


def main():
    chatbot = ChatApplication()

    print("Weather Chatbot Started!")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        try:
            response = chatbot.chat(user_input)
            print(f"Bot: {response}\n")

        except Exception as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
