
print("Welcome to SmartBot! My name is Cody!")
print("You can chat with me. Type 'bye' to exit.")

while True:
    user = input("\nYou: ").lower()

    if "hello" in user or "hi" in user or "hey" in user:
        print("Bot: Hello! How are you?")

    elif "how are you?" in user:
        print("Bot: I am fine! Thanks for asking.")

    elif "your name?" in user or "who are you?" in user:
        print("Bot: I am SmartBot, your friendly chatbot.")

    elif "what is python?" in user:
        print("Bot: Python is a popular programming language.")

    elif "what is ai?" in user or "artificial intelligence" in user:
        print("Bot: AI means Artificial Intelligence. It makes machines perform intelligent tasks.")

    elif "tell me a joke" in user:
        print("Bot: Why do programmers prefer dark mode? Because light attracts bugs!")

    elif "thank you" in user:
        print("Bot: You're welcome!")

    elif "bye" in user or "exit" in user or "goodbye" in user:
        print("Bot: Goodbye! Have a nice day!")
        break

    else:
        print("Bot: Sorry, I don't know the answer to that yet.")
