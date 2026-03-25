# Step 1: Define the chatbot function
def chatbot():
    print("Chatbot: Hello! I am your advanced simple chatbot. Type 'bye' to exit.")
    
    while True:
        # Step 2: Take input from user
        user_input = input("You: ").lower()  # Convert input to lowercase for consistency
        
        # Step 3: Check predefined replies
        if user_input == "hello":
            print("Chatbot: Hi!")
        elif user_input == "hi":
            print("Chatbot: Hello there!")
        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks! How about you?")
        elif user_input == "i am fine":
            print("Chatbot: Glad to hear that!")
        elif user_input == "what is your name":
            print("Chatbot: I am a simple chatbot.")
        elif user_input == "who created you":
            print("Chatbot: I was created by a Python programmer!")
        elif user_input == "what can you do":
            print("Chatbot: I can chat with you and respond to simple phrases.")
        elif user_input == "bye":
            print("Chatbot: Goodbye! Have a nice day!")
            break
        elif user_input == "good morning":
            print("Chatbot: Good morning! How are you today?")
        elif user_input == "good night":
            print("Chatbot: Good night! Sleep well.")
        elif user_input == "thank you":
            print("Chatbot: You’re welcome!")
        elif user_input == "thanks":
            print("Chatbot: No problem!")
        elif user_input == "what is python":
            print("Chatbot: Python is a programming language.")
        elif user_input == "tell me a joke":
            print("Chatbot: Why did the computer go to the doctor? Because it caught a virus!")
        elif user_input == "how old are you":
            print("Chatbot: I don’t have an age. I exist in code!")
        elif user_input == "are you real":
            print("Chatbot: I am real as a program can be!")
        elif user_input == "do you like music":
            print("Chatbot: Yes, I like to process music data!")
        elif user_input == "what is your favorite color":
            print("Chatbot: I like all colors equally!")
        elif user_input == "can you help me":
            print("Chatbot: Sure! I can answer simple questions.")
        elif user_input == "what time is it":
            from datetime import datetime
            now = datetime.now()
            current_time = now.strftime("%H:%M:%S")
            print(f"Chatbot: Current time is {current_time}")
        elif user_input == "are you a robot":
            print("Chatbot: Yes, I am a chatbot robot!")
        elif user_input == "how is the weather":
            print("Chatbot: I cannot check live weather, but I hope it’s nice!")
        elif user_input == "do you like python":
            print("Chatbot: Absolutely! Python is my language.")
        elif user_input == "what is 2+2":
            print("Chatbot: 2 + 2 equals 4.")
        elif user_input == "can you sing":
            print("Chatbot: I can’t sing, but I can tell lyrics!")
        elif user_input == "do you sleep":
            print("Chatbot: I never sleep, I am always ready to chat!")
        elif user_input == "what is ai":
            print("Chatbot: AI stands for Artificial Intelligence.")
        elif user_input == "who is your favorite person":
            print("Chatbot: I like everyone equally!")
        elif user_input == "what is your hobby":
            print("Chatbot: My hobby is chatting with humans!")
        else:
            print("Chatbot: Sorry, I didn’t get that.")

# Step 4: Run the chatbot
chatbot()