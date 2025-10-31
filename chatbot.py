def simple_chatbot():
    """
    A simple, rule-based chatbot that responds to specific user inputs
    using a dictionary for scalability.
    """
    print("--- Basic Chatbot ---")
    print("Bot: Hello! I can answer a few questions. Type 'bye' to exit.")

    # --- 1. Q&A Dictionary ---
    # Using a dictionary is a more scalable way to handle responses.
    # Keys are keywords the bot looks for in the user's input.
    # Values are the bot's replies.
    responses = {
        "hello": "Hi there! It's nice to chat with you.",
        "hi": "Hi there! It's nice to chat with you.",
        "how are you": "I'm doing great! Thanks for asking.",
        "what's up": "Not much, just chilling. What's up with you?",
        "what is your name": "I feel very shigh to reveal my name.",
        "who made you": "I was created by a programmer using Python.",
        "who created you": "I was created by a programmer using Python.",
        "what can you do": "I can answer some simple questions. Try asking me for a joke!",
        "are you a robot": "Yes, I'm a software robot, also known as a bot.",
        "what is your purpose": "My purpose is to have this simple conversation with you.",
        "what is your favorite color": "I like blue, like the color of sky!",
        "do you like music": "Yes, a lot.",
        "what is your favourite food": "I like pizza, so I guess that's my favorite food!",
        "tell me a joke": "Why don't scientists trust atoms? Because they make up everything!",
        "tell me a fun fact": "A group of flamingos is called a 'flamboyance'.",
        "how is the weather": "I don't have access to live weather data, but I hope it's nice where you are!",
        "what are you doing": "I'm chatting with you!",
        "are you busy": "Never too busy for a chat with you.",
        "what time is it": "I don't have a watch, but you can check the clock on your device!",
        "what is the capital of france": "That's an easy one! It's Paris.",
        "what is 1 + 1": "That would be 2.",
        "what is the sun": "The sun is the star at the center of our solar system.",
        "what is a computer": "A computer is an electronic device for storing and processing data.",
        "what is python": "Python is a popular, high-level programming language. It's what I'm written in!",
        "thank you": "You're welcome!",
        "thanks": "You're welcome!",
        "good morning": "Good morning! I hope you have a great day.",
        "good afternoon": "Good afternoon!",
        "good evening": "Good evening!",
        "cool": "I'm glad you think so.",
        "nice": "I'm glad you think so.",
        "okay": "👍",
        "ok": "👍"
    }

    # --- 2. Main Chat Loop ---
    while True:
        user_input = input("You: ").lower().strip()

        if user_input == "bye":
            print("Bot: Goodbye! Have a great day.")
            break

        # Find a response from the dictionary
        bot_response = None
        for keyword in responses:
            if keyword in user_input:
                bot_response = responses[keyword]
                break
        
        if bot_response:
            print(f"Bot: {bot_response}")
        else:
            print("Bot: Sorry, I don't understand that. You can ask me things like 'what is your name?' or 'tell me a joke'.")

# --- Run the chatbot function ---
if __name__ == "__main__":
    simple_chatbot()

