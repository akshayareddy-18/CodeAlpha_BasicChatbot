# Basic Chatbot

def chatbot():
    print("=== Welcome to the Basic Chatbot ===")
    print("Type 'bye' to end the conversation.\n")

    while True:
        user = input("You: ").lower()

        if user == "hello" or user == "hi":
            print("Bot: Hi! Nice to meet you.")

        elif user == "how are you":
            print("Bot: I'm fine, thanks! How about you?")

        elif user == "i am fine" or user == "i'm fine":
            print("Bot: That's great to hear!")

        elif user == "what is your name":
            print("Bot: I am a simple Python Chatbot.")

        elif user == "who created you":
            print("Bot: I was created using Python.")

        elif user == "thank you" or user == "thanks":
            print("Bot: You're welcome!")

        elif user == "bye":
            print("Bot: Goodbye! Have a great day.")
            break

        else:
            print("Bot: Sorry, I don't understand that. Please try another question.")

# Start the chatbot
chatbot()