# Basic Rule-Based Chatbot

def simple_chatbot():
    """
    A simple rule-based chatbot that responds to predefined inputs
    """
    print("🤖 Hello! I'm a simple chatbot. You can start chatting with me!")
    print("Type 'bye', 'exit', or 'quit' to end the conversation.\n")
    
    # Main chat loop
    while True:
        user_input = input("You: ").lower().strip()
        
        # Exit condition
        if user_input in ['bye', 'goodbye', 'exit', 'quit', 'see you']:
            print("🤖 Goodbye! Thanks for chatting with me! 👋")
            break
        
        # Check for greetings
        elif user_input in ['hello', 'hi', 'hey', 'hola']:
            print("🤖 Hi there! 👋 How can I help you today?")
        
        # How are you variations
        elif user_input in ['how are you', 'how are you doing', "what's up", 'how is it going']:
            print("🤖 I'm doing great, thanks for asking! How about you?")
        
        # Name questions
        elif user_input in ['what is your name', 'who are you', 'your name']:
            print("🤖 I'm ChatBot, your friendly virtual assistant!")
        
        # Help request
        elif user_input in ['help', 'what can you do', 'commands']:
            print("🤖 I can respond to simple greetings and questions!")
            print("   Try: hello, how are you, what time is it, tell me a joke, or bye")
        
        # Time questions
        elif 'time' in user_input:
            from datetime import datetime
            current_time = datetime.now().strftime("%H:%M:%S")
            print(f"🤖 The current time is {current_time}")
        
        # Date questions
        elif 'date' in user_input or 'today' in user_input:
            from datetime import datetime
            current_date = datetime.now().strftime("%B %d, %Y")
            print(f"🤖 Today's date is {current_date}")
        
        # Joke requests
        elif user_input in ['tell me a joke', 'joke', 'make me laugh']:
            print("🤖 Why don't scientists trust atoms?")
            print("   Because they make up everything! 😄")
        
        # Weather questions
        elif 'weather' in user_input:
            print("🤖 I'm just a simple bot and don't have real weather data.")
            print("   But I hope the weather is nice where you are! ☀️")
        
        # Thank you responses
        elif user_input in ['thanks', 'thank you', 'thank you so much']:
            print("🤖 You're welcome! 😊")
        
        # How to create a chatbot
        elif 'create' in user_input and 'chatbot' in user_input:
            print("🤖 To create a simple chatbot like me:")
            print("   1. Use if-elif statements to match user input")
            print("   2. Use a while loop to keep the conversation going")
            print("   3. Add predefined responses for common questions")
        
        # Default response for unrecognized input
        else:
            print("🤖 I'm still learning! Could you try asking something else?")
            print("   (Try: hello, how are you, what time is it, tell me a joke)")

# Enhanced version with functions
def enhanced_chatbot():
    """
    Enhanced version with separate functions for different response types
    """
    
    def get_greeting_response():
        responses = [
            "Hi there! 👋",
            "Hello! Nice to meet you!",
            "Hey! How can I help you today?",
            "Hi! I'm here and ready to chat!"
        ]
        import random
        return random.choice(responses)
    
    def get_feeling_response():
        responses = [
            "I'm doing great! Thanks for asking!",
            "I'm just a bunch of code, but I'm functioning perfectly!",
            "I'm awesome! How are you doing?",
            "I'm good! Ready to help you with anything!"
        ]
        import random
        return random.choice(responses)
    
    def get_joke():
        jokes = [
            "Why did the scarecrow win an award? He was outstanding in his field!",
            "Why don't eggs tell jokes? They'd crack each other up!",
            "What do you call a fake noodle? An impasta!",
            "Why did the math book look sad? Because it had too many problems!"
        ]
        import random
        return random.choice(jokes)
    
    def get_help():
        return """🤖 I can help with:
• Greetings (hello, hi)
• Feelings (how are you)
• Time and date
• Jokes
• Simple questions
Just type 'bye' to end our chat!"""
    
    print("🌟 Welcome to Enhanced ChatBot! 🌟")
    print("Type 'help' to see what I can do!\n")
    
    conversation_count = 0
    
    while True:
        user_input = input("You: ").lower().strip()
        conversation_count += 1
        
        # Exit conditions
        if user_input in ['bye', 'goodbye', 'exit', 'quit']:
            print(f"🤖 Goodbye! We had {conversation_count} exchanges. Come back soon! 👋")
            break
        
        # Response mapping
        elif user_input in ['hello', 'hi', 'hey', 'hola']:
            print(f"🤖 {get_greeting_response()}")
        
        elif user_input in ['how are you', 'how are you doing', "what's up"]:
            print(f"🤖 {get_feeling_response()}")
        
        elif user_input in ['tell me a joke', 'joke', 'make me laugh']:
            print(f"🤖 {get_joke()} 😄")
        
        elif user_input == 'help':
            print(get_help())
        
        elif 'time' in user_input:
            from datetime import datetime
            current_time = datetime.now().strftime("%I:%M %p")
            print(f"🤖 It's currently {current_time}")
        
        elif 'date' in user_input:
            from datetime import datetime
            current_date = datetime.now().strftime("%A, %B %d, %Y")
            print(f"🤖 Today is {current_date}")
        
        elif 'your name' in user_input:
            print("🤖 I'm Enhanced ChatBot 2.0! 🤖")
        
        elif 'thank' in user_input:
            print("🤖 You're very welcome! 😊")
        
        else:
            print("🤖 I'm not sure I understand. Type 'help' to see what I can do!")

# Ultra-simple version for beginners
def basic_chatbot():
    """
    Most basic version demonstrating core concepts
    """
    print("ChatBot: Hello! Type something to chat (type 'bye' to exit)")
    
    while True:
        user_input = input("You: ").lower()
        
        if user_input == 'bye':
            print("ChatBot: Goodbye!")
            break
        elif user_input == 'hello':
            print("ChatBot: Hi there!")
        elif user_input == 'how are you':
            print("ChatBot: I'm fine, thank you!")
        elif user_input == 'what is your name':
            print("ChatBot: I'm a simple chatbot!")
        else:
            print("ChatBot: I don't understand that yet.")

# Main program
if __name__ == "__main__":
    print("Choose your chatbot version:")
    print("1. Simple Chatbot")
    print("2. Enhanced Chatbot") 
    print("3. Basic Chatbot (Beginner)")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    if choice == "1":
        simple_chatbot()
    elif choice == "2":
        enhanced_chatbot()
    elif choice == "3":
        basic_chatbot()
    else:
        print("Invalid choice. Starting simple chatbot...")
        simple_chatbot()

        