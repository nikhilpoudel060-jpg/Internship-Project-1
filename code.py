import random
 
 
def get_response(user_input):
    """Return a chatbot response based on simple if-else rules."""
    text = user_input.lower().strip()
 
    # --- Exit commands ---
    if text in ("bye", "exit", "quit", "goodbye", "see you"):
        return "EXIT"
 
    # --- Greetings ---
    elif text in ("hi", "hello", "hey", "hola", "yo"):
        greetings = ["Hello there!", "Hi! How can I help you today?", "Hey! Nice to see you."]
        return random.choice(greetings)
 
    elif "good morning" in text:
        return "Good morning! Hope you have a great day ahead."
 
    elif "good night" in text:
        return "Good night! Sleep well."
 
    # --- Small talk ---
    elif "how are you" in text:
        return "I'm just a program, but I'm running smoothly! How about you?"
 
    elif "your name" in text:
        return "I'm ChatBot, a simple rule-based assistant."
 
    elif "what can you do" in text or "help" in text:
        return "I can greet you, chat a little, and say goodbye. Try saying 'hi', 'how are you', or 'bye'."
 
    elif "thank" in text:
        return "You're welcome!"
 
    elif "weather" in text:
        return "I can't check live weather, but I hope it's nice where you are!"
 
    elif "joke" in text:
        return "Why did the computer go to therapy? It had too many unresolved issues."
 
    # --- Fallback ---
    else:
        return "Sorry, I didn't understand that. Could you rephrase it?"
 
 
def chat():
    """Main loop that keeps the conversation going until the user exits."""
    print("ChatBot: Hello! I'm a simple rule-based chatbot. Type 'bye' to exit.")
 
    while True:
        user_input = input("You: ")
 
        if not user_input.strip():
            print("ChatBot: Please type something.")
            continue
 
        response = get_response(user_input)
    
        if response == "EXIT":
            print("ChatBot: Goodbye! Have a great day.")
            break
        else:
            print(f"ChatBot: {response}")
 
 
if __name__ == "__main__":
    chat()