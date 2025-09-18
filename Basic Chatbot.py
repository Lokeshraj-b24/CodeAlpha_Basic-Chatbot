def chatbot():
    print("🤖 Chatbot: Hello! Type 'bye' to end the chat.")
    
    while True:
        user_input = input("\nYou: ").lower()

        if user_input in ["hi", "hi there", "hello", "hey", "hey there", "hi buddy"]:
            print("🤖 Chatbot: Hello there! good to see you, how are you.")

        elif user_input in ["i'm fine", "i am fine", "great", "i'm doing well"]:
            print("🤖 Chatbot: That's good to hear.")

        elif user_input == "how are you":
            print("🤖 Chatbot: I'm feeling Great today, thanks!")

        elif user_input == "are you human":
            print("🤖 Chatbot: No! I'm Chatbot.")

        elif user_input in ["what can you able to do", "what can you able to do?", "what will you do", "what are you Capable of"]:
            print("🤖 Chatbot: I can able to Create and share a Idea for you, Help With your Homework and lot more.")

        elif user_input == "help with my homework":
            print("🤖 Chatbot: That's greet! and I almost forgot that I'm Limited edition, So do it your self.")

        elif user_input in ["bye", "byee", "see you", "bye bye", "okay see you"]:
            print("🤖 Chatbot: Goodbye! See you soon 👋.")
            break

        else:
            print("🤖 Chatbot: Sorry, I don't understand that.")

# Run the chatbot
chatbot()