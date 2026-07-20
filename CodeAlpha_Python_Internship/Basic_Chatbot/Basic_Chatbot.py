def chatbot():
    print("===== BASIC CHATBOT =====")
    print("Type 'bye' to exit.\n")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi! Welcome.")
        elif user == "hi":
            print("Bot: Hello! Nice to meet you.")
        elif user == "how are you":
            print("Bot: I'm fine, thanks! How about you?")
        elif user == "i am fine":
            print("Bot: That's great to hear!")
        elif user == "what is your name":
            print("Bot: I am a simple Python chatbot.")
        elif user == "who created you":
            print("Bot: I was created as a CodeAlpha internship project.")
        elif user == "what can you do":
            print("Bot: I can answer simple predefined questions.")
        elif user == "python":
            print("Bot: Python is a popular programming language.")
        elif user == "help":
            print("Bot: Try saying hello, how are you, what is your name, or bye.")
        elif user == "thanks":
            print("Bot: You're welcome!")
        elif user == "thank you":
            print("Bot: Happy to help!")
        elif user == "good morning":
            print("Bot: Good morning! Have a wonderful day.")
        elif user == "good afternoon":
            print("Bot: Good afternoon!")
        elif user == "good night":
            print("Bot: Good night! Take care.")
        elif user == "bye":
            print("Bot: Goodbye! Have a great day.")
            break
        else:
            print("Bot: Sorry, I don't understand that. Type 'help' to see what you can ask.")

chatbot()