def chatbot():

    print("================================")
    print("      Welcome to ChatBot")
    print(" Type 'bye' to end the chat")
    print("================================\n")

    while True:

        user = input("You: ").lower()

        # Greetings
        if user == "hello" or user == "hi":
            print("Bot: Hello! Nice to meet you.")

        elif user == "how are you":
            print("Bot: I'm fine, thanks for asking!")

        elif user == "what is your name":
            print("Bot: My name is CodeAlpha ChatBot.")

        elif user == "who created you":
            print("Bot: I was created using Python programming.")

        # Personal Questions
        elif user == "what can you do":
            print("Bot: I can chat with you using predefined replies.")

        elif user == "tell me a joke":
            print("Bot: Why do programmers prefer dark mode? Because light attracts bugs!")

        elif user == "which language do you speak":
            print("Bot: I understand simple English.")

        elif user == "what is python":
            print("Bot: Python is a popular programming language.")

        elif user == "what is your favorite color":
            print("Bot: I like blue color!")

        elif user == "good morning":
            print("Bot: Good morning! Have a great day!")

        elif user == "good night":
            print("Bot: Good night! Sweet dreams!")

        elif user == "thank you":
            print("Bot: You're welcome!")

        elif user == "help":
            print("Bot: Try typing hello, joke, python, or bye.")

        # Exit
        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        # Default Reply
        else:
            print("Bot: Sorry, I don't understand that.")

# Run chatbot
chatbot()
