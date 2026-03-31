# Rule-Based AI Chatbot

def chatbot():
    responses = {
        "hello": "Hi there!",
        "hi": "Hello!",
        "how are you": "I'm doing great!",
        "what is your name": "I am a simple AI chatbot.",
        "bye": "Goodbye! Have a nice day!"
    }

    print("Chatbot started (type 'bye' to exit)\n")

    while True:
        user_input = input("You: ").lower().strip()

        if user_input == "bye":
            print("Bot: Goodbye!")
            break

        reply = responses.get(user_input, "I don't understand. Try something else.")
        print("Bot:", reply)


if __name__ == "__main__":
    chatbot()